import os
import json
from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# کلید جدید خود را در متغیر محیطی GROQ_API_KEY یا اینجا قرار دهید
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "your Groq API")
PROXY_URL = None


class ChatReq(BaseModel):
    message: str
    model: str
    language: str = "auto"
    system_instruction: Optional[str] = None
    project_context: dict = {}


@app.get("/api/models")
async def get_models():
    try:
        async with httpx.AsyncClient(proxies=PROXY_URL, timeout=15.0) as client:
            res = await client.get(
                "https://api.groq.com/openai/v1/models",
                headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
            )
            data = res.json()
            models = [
                {"id": m["id"], "label": f"{m['id']} (Groq)"}
                for m in data.get("data", [])
                if "whisper" not in m["id"] and "guard" not in m["id"]
            ]
            if models:
                return {"models": models}
    except Exception:
        pass
    return {
        "models": [
            {"id": "llama-3.3-70b-versatile", "label": "Llama 3.3 70B Versatile (Groq)"},
            {"id": "llama-3.1-8b-instant", "label": "Llama 3.1 8B Instant (Groq)"},
            {"id": "openai/gpt-oss-120b", "label": "GPT-OSS 120B (Groq)"},
        ]
    }


@app.post("/api/ai/chat")
async def chat(req: ChatReq):
    base_rules = req.system_instruction or (
        "تو دستیار تخصصی برنامه‌ریزی شهری هستی و به زبان فارسی پاسخ می‌دهی.\n"
        "خروجی تو باید حتماً یک آبجکت JSON معتبر با دو کلید زیر باشد:\n"
        '1. "answer": متن پاسخ فارسی به کاربر (توضیح نتیجه یا تغییر اعمال‌شده).\n'
        '2. "actions": آرایه‌ای از فرمان‌های اجرایی (اگر تغییر یا عملی خواسته نشده، آرایه خالی [] بگذار).\n'
    )

    system_prompt = (
        f"{base_rules}\n\n"
        "الزام مهم خروجی JSON:\n"
        "پاسخ خود را فقط و فقط در قالب یک آبجکت JSON با کلیدهای \"answer\" و \"actions\" برگردان.\n"
        "علاوه بر فرمان‌های بالا، برای تغییر مستقیم مساحت یک کاربری موجود در پروژه از این دستور استفاده کن:\n"
        '{"type": "set_landuse_area", "use": "نام کاربری", "area": 1500000}\n\n'
        f"داده‌های زنده و وضعیت فعلی پروژه در مرورگر کاربر:\n"
        f"{json.dumps(req.project_context, ensure_ascii=False)}"
    )

    try:
        async with httpx.AsyncClient(proxies=PROXY_URL, timeout=30.0) as client:
            res = await client.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
                json={
                    "model": req.model,
                    "response_format": {"type": "json_object"},
                    "temperature": 0.1,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": req.message},
                    ],
                },
            )
            data = res.json()
            if res.status_code != 200:
                err_msg = data.get("error", {}).get("message", str(data))
                return {
                    "answer": f"❌ خطای سرور Groq (کد {res.status_code}): {err_msg}",
                    "actions": [],
                }

            raw_content = data["choices"][0]["message"]["content"]
            parsed = json.loads(raw_content)

            return {
                "answer": parsed.get("answer", ""),
                "actions": parsed.get("actions", []),
            }

    except Exception as e:
        return {"answer": f"❌ خطای سرور پایتون: {str(e)}", "actions": []}


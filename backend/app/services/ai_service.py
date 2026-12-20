import os
from typing import Any


class AIService:
    def __init__(self):
        self.provider = os.getenv("AI_PROVIDER", "mock").lower()
        self.gemini_key = os.getenv("GEMINI_API_KEY", "")
        self.ollama_base = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "llama3.1")

    async def generate_blog(self, topic: str, tags: str = "") -> dict:
        if self.provider == "gemini" and self.gemini_key:
            text = await self._gemini(f"Write a comprehensive SEO-optimized blog post about '{topic}'. Tags: {tags}. Return markdown with title, headings, code examples, and conclusion.", "")
            return {"title": f"{topic} - Complete Guide", "content": text, "provider": "gemini"}
        if self.provider == "ollama":
            text = await self._ollama(f"Write a comprehensive SEO-optimized blog post about '{topic}'. Tags: {tags}.", "")
            return {"title": f"{topic} - Complete Guide", "content": text, "provider": "ollama"}
        return self._mock_blog(topic, tags)

    async def optimize_seo(self, title: str, content: str) -> dict:
        if self.provider == "gemini" and self.gemini_key:
            text = await self._gemini(f"Optimize for SEO. Title: {title}. Content: {content[:1500]}. Return JSON with seo_title, seo_description, keywords.", "")
            return {"seo_title": title, "seo_description": text[:300], "provider": "gemini"}
        if self.provider == "ollama":
            text = await self._ollama(f"SEO meta title and description for: {title}", "")
            return {"seo_title": title, "seo_description": text[:300], "provider": "ollama"}
        return self._mock_seo(title, content)

    def _mock_blog(self, topic: str, tags: str) -> dict:
        content = f"""# {topic}

## Introduction
This is a demo-mode blog post about **{topic}**. It demonstrates the TechSikho AI Automation Platform's content generation capability.

## Key Points
- Understanding the fundamentals of {topic}
- Practical implementation steps
- Common challenges and solutions
- Best practices and recommendations

## Conclusion
{topic} is a valuable area for developers and learners. Explore it further with hands-on practice.

> Generated in demo mode. Configure GEMINI_API_KEY or OLLAMA for AI-generated content.
"""
        return {"title": f"{topic} - Complete Guide", "content": content, "provider": "mock", "tags": tags}

    def _mock_seo(self, title: str, content: str) -> dict:
        return {
            "seo_title": f"{title} | TechSikho",
            "seo_description": f"Learn about {title}. Comprehensive guide with practical examples.",
            "keywords": title.split()[:5],
            "provider": "mock",
        }

    async def _gemini(self, prompt: str, context: str) -> str:
        import google.generativeai as genai
        genai.configure(api_key=self.gemini_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        r = await model.generate_content_async((context + "\n" + prompt).strip())
        return r.text or ""

    async def _ollama(self, prompt: str, context: str) -> str:
        import httpx
        url = f"{self.ollama_base}/api/generate"
        payload = {"model": self.ollama_model, "prompt": (context + "\n" + prompt).strip(), "stream": False}
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(url, json=payload)
            r.raise_for_status()
            return r.json().get("response", "")

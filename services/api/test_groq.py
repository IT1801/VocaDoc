import asyncio
from app.services.llm.groq_client import stream_response

async def main():
    try:
        async for chunk in stream_response([{"role": "user", "content": "hello"}], "system prompt"):
            print(chunk, end="", flush=True)
    except Exception as e:
        print("ERROR:", e)

if __name__ == "__main__":
    asyncio.run(main())

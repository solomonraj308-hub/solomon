import json
from groq import Groq
from playwright.sync_api import sync_playwright

def check_website_title(url: str) -> str:
    print(f"\n[Agent Tool Running] Opening {url} in Playwright...")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        title = page.title()
        browser.close()
        return title

client = Groq()

tools = [{
    "type": "function",
    "function": {
        "name": "check_website_title",
        "description": "Opens a URL in a browser and returns the page title.",
        "parameters": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"]
        }
    }
}]

messages = [{"role": "user", "content": "Go to https://saucedemo.com and tell me the page title."}]

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)

tool_call = response.choices[0].message.tool_calls[0]
args = json.loads(tool_call.function.arguments)
result = check_website_title(args["url"])

print(f"\n[Agent Final Answer]: The title of {args['url']} is '{result}'.")

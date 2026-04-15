import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv
from google import genai


def read_text_file(path: str) -> str:
    return Path(path).read_text(encoding="utf-8").strip()


def fetch_openapi_schema(url: str) -> dict:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def extract_endpoint(schema: dict, target_path: str, target_method: str) -> dict:
    paths = schema.get("paths", {})

    if target_path not in paths:
        sample_paths = list(paths.keys())[:10]
        raise ValueError(
            f"Path '{target_path}' not found in schema. Sample paths: {sample_paths}"
        )

    method_key = target_method.lower()
    methods = paths[target_path]

    if method_key not in methods:
        raise ValueError(
            f"Method '{target_method}' not available for '{target_path}'. "
            f"Available methods: {list(methods.keys())}"
        )

    endpoint = methods[method_key]

    return {
        "path": target_path,
        "method": target_method.upper(),
        "summary": endpoint.get("summary", ""),
        "description": endpoint.get("description", ""),
        "parameters": endpoint.get("parameters", []),
        "requestBody": endpoint.get("requestBody", {}),
        "responses": endpoint.get("responses", {}),
    }


def build_prompt(template: str, user_story: str, endpoint_info: dict) -> str:
    endpoint_text = json.dumps(endpoint_info, indent=2)
    return (
        template.replace("{{USER_STORY}}", user_story)
        .replace("{{ENDPOINT_INFO}}", endpoint_text)
    )


def call_gemini(prompt: str, model_name: str, api_key: str) -> str:
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
    )
    return response.text.strip()


def save_output(code: str, output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(code + "\n", encoding="utf-8")


def main() -> None:
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    openapi_url = os.getenv("OPENAPI_URL")
    target_path = os.getenv("TARGET_PATH")
    target_method = os.getenv("TARGET_METHOD", "GET")
    model_name = os.getenv("MODEL", "gemini-2.5-flash")

    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY in .env")
    if not openapi_url:
        raise ValueError("Missing OPENAPI_URL in .env")
    if not target_path:
        raise ValueError("Missing TARGET_PATH in .env")

    prompt_template = read_text_file("prompt.md")
    user_story = read_text_file("user_story.md")
    schema = fetch_openapi_schema(openapi_url)
    endpoint_info = extract_endpoint(schema, target_path, target_method)
    final_prompt = build_prompt(prompt_template, user_story, endpoint_info)
    generated_code = call_gemini(final_prompt, model_name, api_key)

    output_path = "outputs/generated_tests.py"
    save_output(generated_code, output_path)

    print(f"Generated tests saved to: {output_path}")


if __name__ == "__main__":
    main()
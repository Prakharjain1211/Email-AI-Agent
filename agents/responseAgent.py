from langchain.prompts import PromptTemplate
from config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI
from utils.formatter import format_email


def generate_response(email: dict, summary: str, recipient_name: str, your_name: str) -> str:
    """
    Generates a formal email reply using LLM and formats it.

    Args:
        email (dict): Contains "subject" and "body"
        summary (str): Pre-generated summary of email
        recipient_name (str): Name of the person you're replying to
        your_name (str): Your name (sender)

    Returns:
        str: Fully formatted email reply
    """

    # Define prompt template
    prompt_template = PromptTemplate(
        input_variables=["sender", "subject", "content", "summary"],
        template=(
            "You are an email assistant.\n"
            "- Do NOT use placeholders like [User's Name]\n"
            "- Do NOT include greeting or signature\n"
            "- Write a professional and concise reply\n\n"

            "Email Details:\n"
            "From: {sender}\n"
            "Subject: {subject}\n"
            "Content: {content}\n"
            "Summary: {summary}\n\n"

            "Reply:"
        )
    )

    # Fill prompt
    prompt = prompt_template.format(
        sender=recipient_name,  # person you're replying to
        subject=email.get("subject", ""),
        content=email.get("body", ""),
        summary=summary
    )

    # Initialize model (cheap + good)
    model = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.4,   # slightly controlled
        max_tokens=200,    # prevent long responses
        openai_api_key=OPENAI_API_KEY
    )

    # Call LLM
    response = model.invoke(prompt)

    # Extract response text
    response_text = response.content if hasattr(response, "content") else str(response)

    # Format final email (adds greeting + signature)
    formatted_response = format_email(
        email.get("subject", ""),
        recipient_name,
        response_text,
        your_name
    )

    return formatted_response.strip()

from langchain.prompts import PromptTemplate
from config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI
from utils.formatter import cleanText


def summarize_email(email: dict) -> str:
    """
    Summarizes an email into 2–3 concise sentences using an LLM.

    Args:
        email (dict): Must contain "body"

    Returns:
        str: Cleaned summary text
    """

    prompt_template = PromptTemplate(
        input_variables=["content"],
        template=(
            "Summarize the following email in 2–3 concise sentences.\n\n"
            "Email:\n{content}\n\n"
            "Return only the summary."
        )
    )

    # Fill template with email body 
    prompt = prompt_template.format(
        content=email.get("body", "")
    )

    # Initialize model (cheap + good choice ✅)
    model = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.3,      # slightly creative but still controlled
        max_tokens=100,       # ✅ prevents long/expensive outputs
        openai_api_key=OPENAI_API_KEY
    )

    # Call LLM
    response = model.invoke(prompt)

    # Extract text safely
    summary_text = response.content if hasattr(response, "content") else str(response)

    # Clean formatting (remove extra spaces/newlines)
    return cleanText(summary_text)

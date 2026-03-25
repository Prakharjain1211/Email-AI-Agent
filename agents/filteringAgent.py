from langchain.prompts import PromptTemplate
from config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI
from utils.logger import get_logger
from utils.formatter import cleanText  # Make sure function name matches your file

# Initialize logger for debugging
logger = get_logger(__name__)

def filterEmail(email: dict) -> str:
    """
    Uses an LLM to analyze the email and classify its type.

    Categories:
      - spam
      - urgent
      - needs_review
      - informational

    Args:
        email (dict): Must contain "subject" and "body"

    Returns:
        str: classification label
    """

    # Define prompt template for LLM
    promptTemplate = PromptTemplate(
        input_variables=["subject", "content"],
        template=(
            """Analyze the following email with subject: {subject}
            and content: {content}

            Classify the email into ONE of the following categories:
            - spam (unwanted or irrelevant)
            - urgent (needs immediate attention)
            - needs_review (requires human review)
            - informational (just for info)

            Return ONLY the category name."""
        )
    )

    # Fill the template with actual email data
    prompt = promptTemplate.format(
        subject=email.get("subject", ""),
        content=email.get("body", "")
    )

    # Initialize OpenAI chat model
    model = ChatOpenAI(
        model="gpt-3.5-turbo",   # ⚠️ older model, can upgrade
        temperature=0.2,         # low randomness → consistent classification
        openai_api_key=OPENAI_API_KEY
    )

    # Send prompt to LLM and get response
    response = model.invoke(prompt)

    # Extract text output properly (important fix)
    classificationText = cleanText(response.content.lower())

    # Log raw output for debugging
    logger.debug("Raw model output: %s", classificationText)

    # Rule-based normalization (to ensure strict output)
    if "needs_review" in classificationText or "needs review" in classificationText:
        return "needs_review"
    elif "urgent" in classificationText:
        return "urgent"
    elif "spam" in classificationText:
        return "spam"
    else:
        return "informational"

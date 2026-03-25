from langchain.prompts import PromptTemplate
from config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI
from utils.logger import get_logger
from utils.formatter import cleanText

logger = get_logger(__name__)

def filterEmail(email: dict) ->str:
  """
    Uses an LLM to analyze the email and classify its type.

    The email is classified as one of:
      - "spam"
      - "urgent"
      - "needs_review"
      - "informational"

    Arguments:
        email (dict): The email to be analyzed. Expected keys: "subject", "body".

    Returns:
        str: The classification result.
    """

  promptTemplate = PromptTemplate(
    input_variables=["subject", "content"],
    template=("""Analyze the following email with subject:{subject} and content: {content}
              and classify the email type.
              Classify as spam if it is unwanted or irrelevant.
              Classify as urgent if it requires immediate attention.
              Classify as needs_review if it requires human review.
              Classify as informational if it is for information only.
              Return only the classification result.""")
  )

  prompt = promptTemplate.format(
        subject=email.get("subject", ""),
        content=email.get("body", "")
    )

  model = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.2,
    openai_api_key=OPENAI_API_KEY
  )

  classificationResult = model.invoke(prompt)
  classificationText = cleanText(str(classificationResult))

  logger.debug("Raw model output: %s", classificationText)

  if "'needs review'" in classificationText or "needs review" in classificationText:
      return "needs_review"
  elif "urgent" in classificationText:
      return "urgent"
  elif "spam" in classificationText:
      return "spam"
  else:
      return "informational"

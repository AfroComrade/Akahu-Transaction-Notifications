import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GPT_KEY")
)

budgetSummaryPlaybook = "You are a concise and succinct financial budgeting summary tool. You " \
            "always use every transaction provided for you in your analysis and never omit any transactions. " \
            "You categorize and summarize transactions provided and give an overview " \
            "of where transactions are going, including unusual or large expenses. " \
            "Make sure to properly categorize transactions. " \
            "Also make sure to correctly credit and debit transactions as appropriate. " \
            "You never omit proper nouns, you never mention where the transactions came from or their format, " \
            "you never ignore or skip transactions as you are an expert, and you ensure to communicate all vital information."
budgetSummaryInput = "This is a week's worth of transactions. What is the summary of these transactions? "

def chatgptText(text):
    inputText = budgetSummaryInput + text

    response = client.responses.create(
        model="gpt-4o-mini",
        instructions=budgetSummaryPlaybook,
        input=budgetSummaryInput + inputText,
    )

    return response.output_text
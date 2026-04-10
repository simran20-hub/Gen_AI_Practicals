from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

from dotenv import load_dotenv
load_dotenv()

llm=ChatGroq(model="llama-3.3-70b-versatile")

def extract(article_text):
    prompt=""" From the below news article extract revenue and eps in JSON output format containiing
    the following keys: 'company_name','revenue_actual', eps_actual', 'revenue_expected', 'eps_expected'
    
    Only return the valid JSON. No Preamble
    
    Article
    ============
    {article}
    """

    pt=PromptTemplate.from_template(prompt)

    global llm

    chain=pt|llm

    response=chain.invoke({"article":article_text})

    parser=JsonOutputParser()

    try:
        res=parser.parse(response.content)
    except OutputParserException:
        raise OutputParserException("Context too big. Unable to parse jobs")
    
    return res

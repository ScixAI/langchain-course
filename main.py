from dotenv import load_dotenv
from pathlib import Path
load_dotenv(dotenv_path=Path(__file__).parent / ".env", override=True)
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama


def main():
    print("Hello from langchain-course!")
    information = """
    Elon Reeve Musk (/ˈiːlɒn/ ⓘ EE-lon; born June 28, 1971) is an industrialist. He is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX and has been the wealthiest person in the world since 2025, briefly becoming the only trillionaire (in terms of US dollars) in June 2026; as of December 2026, Forbes estimates his net worth to be $919 billion. Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989; he has Canadian citizenship as his mother Maye was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California, United States, to pursue business ventures. In 1995, he co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal.
    """
    summary_template = """
    given the information {information} abot a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """
    #Langchain Prompt Template Object
    summary_prompt_template = PromptTemplate(
        input_variables=[information], template=summary_template   
    )

    #Langchain OpenAI object
    llm = ChatOpenAI(temperature=1, model="gpt-6-luna")
    #llm = ChatOllama(temperature=0, model="gemma3:270m")

    #Runnable Object --> format input and pass promnpot string to the LLM (resulting chain)
    chain = summary_prompt_template | llm

    #Invoke the runnable object using the invoke method
    response = chain.invoke(input={"information": information})

    print(response.content)

if __name__ == "__main__":
    main()

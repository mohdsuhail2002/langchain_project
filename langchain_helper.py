from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from secret_key import groq_api_key

import os

os.environ["GROQ_API_KEY"] = groq_api_key

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.8
)


def generate_restaurant_name_and_items(cuisine):

    # Chain 1: Restaurant Name
    prompt_template_name = PromptTemplate(
        input_variables=["cuisine"],
        template="I want to open a restaurant for {cuisine} food. Suggest a fancy name for this."
    )

    name_chain = prompt_template_name | llm

    # Chain 2: Menu Items
    prompt_template_items = PromptTemplate(
        input_variables=["restaurant_name"],
        template="Suggest some menu items for {restaurant_name}. Return it as a comma separated string"
    )

    food_items_chain = prompt_template_items | llm

    restaurant_name = name_chain.invoke({
        "cuisine": cuisine
    })

    menu_items = food_items_chain.invoke({
        "restaurant_name": restaurant_name.content
    })

    return {
        "restaurant_name": restaurant_name.content,
        "menu_items": menu_items.content
    }


if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))

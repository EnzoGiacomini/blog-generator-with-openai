import openai
from dotenv import dotenv_values

config = dotenv_values(".env")

openai.api_key = config["OPENAI_API_KEY"]

keep_writing = True


def generate_blog(paragraph_topic):
    response = openai.responses.create(
        model="gpt-5.4-mini",
        input="Write a paragraph about the following topic: " + paragraph_topic,
        max_output_tokens=400,
    )

    retrieve_blog = response.output_text

    return retrieve_blog


while keep_writing:
    answer = input("Write a paragraph? Y for yes, anything else for no. ")
    if answer == "Y":
        paragraph_topic = input("What should this paragraph talk about? ")
        print(generate_blog(paragraph_topic))
    else:
        keep_writing = False

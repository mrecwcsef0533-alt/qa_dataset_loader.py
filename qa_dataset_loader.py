from datasets import Dataset
import json
data=[
    {
        'question':"what is a data structures.",
        'answer':'It is an collection of data.'
    },
    {
        'question':"what is a data type",
        'answer':"It can be store the different data types"
    },
    {
        'question':"what is variable",
        'answer':"It stores the memory location."
    },
    {
        'question':"what is string",
        'answer':"It is a collection of character."
    },
    {
        'question':"what is encoder",
        'answer':"It allows multiple inputs and single output."
    },
    {
        'question':"what is a semiconductor",
        'answer':"It allows current pass through between conductor and insulator."
    },
    {
        'question':"Explain feedback",
        'answer':"sending output to the input."
    }, 
    {
        'question':"what is relay",
        'answer':"It sense the fault"
    }
]
with open("qa_loaddataset.json", "w")as \
file:
   json.dump(data,file,indent=4)
print("Q&A saved as qa_loaddataset.json")
dataset=Dataset.from_list(data)
print(dataset)
for item in dataset:
   print("\n Question:",item["question"])
   print("\n answer:",item["answer"])

# mini rag
this is minimal rag implementation of the RAG model question answering

## Requirements

- Python 3.8 or later 

#### Install Python using MiniConda

1) Download and install miniconda

2) create a new env using the following comand: $ conda create -n mini-rag-app python=3.8

3) Activate the env: 
$ conda activate mini-rag-app
###
$

### Install the requiered packages:

$ pip install -r requirements.txt 

### Setup the enviroment varables

$ cp .env1.examples .env1

'''
set your env variables in the .env1 file  like openai key
'''


## run the fastapi server

'''bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
'''

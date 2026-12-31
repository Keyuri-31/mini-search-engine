# Mini Search Engine

A boolean search engine built from scratch in Python, with no search libraries.

## What it does

- Cleans and tokenizes text
- Builds an inverted index (each word maps to the set of documents that contain it)
- Answers AND and OR queries using set operations

## Run it

    python search_engine.py

## Example

    docs = ["python is fun", "java is fast", "python is popular and fast"]
    index = build_index(docs)

    search_and(index, "python fast")   # {2}
    search_or(index, "python java")    # {0, 1, 2}

## Status

- Done: tokenizer, inverted index, AND / OR search
- In progress: TF-IDF relevance ranking, FastAPI search endpoint
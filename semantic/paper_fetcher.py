#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @author   : liuquan
# @date     : 2025/12/11:22:18
from .semantic_scholar_client import SemanticScholarClient
from .arxiv_client import ArxivClient
from .crossref_client import CrossRefClient
from .openalex_client import OpenAlexClient

class PaperFetcher:

    clients = {
        "semantic_scholar": SemanticScholarClient(),
        "arxiv": ArxivClient(),
        "crossref": CrossRefClient(),
        "openalex": OpenAlexClient()
    }

    @staticmethod
    def fetch(source: str, query: str, limit: int = 20):
        client = PaperFetcher.clients.get(source)
        if not client:
            raise ValueError(f"Unsupported source: {source}")

        raw_list = client.search(query, limit)
        return [client.normalize(item) for item in raw_list]


if __name__ == '__main__':
    papers = PaperFetcher.fetch(
        source="semantic_scholar",
        query="large language model",
        limit=10
    )

    print(papers[0])

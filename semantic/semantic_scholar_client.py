#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @author   : liuquan
# @date     : 2025/12/11:22:17
import requests
from .base_client import BaseClient
from .config import PAPER_SOURCES

class SemanticScholarClient(BaseClient):

    def search(self, query: str, limit: int):
        url = f"{PAPER_SOURCES['semantic_scholar']['base_url']}/paper/search"
        params = {
            "query": query,
            "limit": limit,
            "fields": PAPER_SOURCES['semantic_scholar']['fields']
        }
        resp = requests.get(url, params=params)
        return resp.json().get("data", [])

    def normalize(self, raw):
        return {
            "title": raw.get("title"),
            "authors": [a["name"] for a in raw.get("authors", [])],
            "year": raw.get("year"),
            "abstract": raw.get("abstract"),
            "doi": raw.get("doi"),
            "url": raw.get("url"),
            "citations": raw.get("citations", []),
            "references": raw.get("references", [])
        }

#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @author   : liuquan
# @date     : 2025/12/11:22:18
import requests
from .base_client import BaseClient

class OpenAlexClient(BaseClient):

    def search(self, query, limit):
        url = "https://api.openalex.org/works"
        params = { "search": query, "per-page": limit }
        return requests.get(url, params=params).json().get("results", [])

    def normalize(self, raw):
        return {
            "title": raw.get("display_name"),
            "authors": [a["author"]["display_name"] for a in raw.get("authorships", [])],
            "year": raw.get("publication_year"),
            "abstract": raw.get("abstract"),
            "doi": raw.get("doi"),
            "url": raw.get("id"),
            "citations": raw.get("cited_by_count"),
            "references": raw.get("referenced_works")
        }

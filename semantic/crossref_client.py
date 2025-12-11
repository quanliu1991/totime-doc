#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @author   : liuquan
# @date     : 2025/12/11:22:17
import requests
from .base_client import BaseClient

class CrossRefClient(BaseClient):

    def search(self, query, limit):
        url = "https://api.crossref.org/works"
        params = { "query": query, "rows": limit }
        return requests.get(url, params=params).json()["message"]["items"]

    def normalize(self, raw):
        return {
            "title": raw.get("title", [""])[0],
            "authors": [a["family"] for a in raw.get("author", [])],
            "year": raw.get("issued", {}).get("date-parts", [[None]])[0][0],
            "abstract": raw.get("abstract"),
            "doi": raw.get("DOI"),
            "url": raw.get("URL"),
            "citations": [],
            "references": raw.get("reference", [])
        }

#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @author   : liuquan
# @date     : 2025/12/11:22:17
import feedparser
from .base_client import BaseClient
from .config import PAPER_SOURCES

class ArxivClient(BaseClient):

    def search(self, query, limit):
        url = PAPER_SOURCES["arxiv"]["base_url"] + \
              f"?search_query=all:{query}&start=0&max_results={limit}"
        feed = feedparser.parse(url)
        return feed.entries

    def normalize(self, raw):
        return {
            "title": raw.title,
            "authors": [a.name for a in raw.authors],
            "year": raw.published[:4],
            "abstract": raw.summary,
            "doi": raw.get("arxiv_doi"),
            "url": raw.links[0]["href"],
            "citations": [],
            "references": []
        }

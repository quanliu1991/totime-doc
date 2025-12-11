#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @author   : liuquan
# @date     : 2025/12/11:22:16
PAPER_SOURCES = {
    "semantic_scholar": {
        "base_url": "https://api.semanticscholar.org/graph/v1",
        "fields": "title,authors,year,abstract,url,citations,references"
    },
    "arxiv": {
        "base_url": "http://export.arxiv.org/api/query"
    },
    "crossref": {
        "base_url": "https://api.crossref.org/works"
    },
    "openalex": {
        "base_url": "https://api.openalex.org/works"
    }
}

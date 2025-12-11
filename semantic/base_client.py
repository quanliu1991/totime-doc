#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @author   : liuquan
# @date     : 2025/12/11:22:17
import abc


class BaseClient(abc.ABC):

    @abc.abstractmethod
    def search(self, query: str, limit: int):
        """调用 API 获取原始数据"""
        pass

    @abc.abstractmethod
    def normalize(self, raw_item):
        """标准化每篇论文结构"""
        pass

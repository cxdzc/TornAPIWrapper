"""
The MIT License (MIT)

Copyright (c) 2023-Present cxdzc

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the "Software"),
to deal in the Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
DEALINGS IN THE SOFTWARE.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..params.builders import build_params
from ..type_hints import SortOptions, ForumSearchFilterOptions

if TYPE_CHECKING:
    from ..client_async import TornAPIWrapperAsync

class Forum:
    """
    Forum API endpoints.
    """

    def __init__(self, api: TornAPIWrapperAsync):
        self.api = api

    async def get_categories(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get publicly available forum categories.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/forum/categories", build_params(self.get_categories, locals()))

    async def get_posts(self, thread_id: int, striptags: bool = True, offset: int = None, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get specific forum thread posts.
        API key (Public).
        Returns 20 posts per page for a specific thread.
        By default, it uses 'offset', but it's possible to filter posts with 'from' & 'to' parameters.
        :param thread_id: Thread id.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param offset: Offset used for paging.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/forum/posts", build_params(self.get_posts, locals()))

    async def get_search(self, name: str = None, target: int = None, forum_filters: ForumSearchFilterOptions = "all", forum_category: int = None, striptags: bool = True, cursor: str = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Search forum posts.
        API key (Public).
        Requires public access key.
        Searches the publicly available forum categories the same way the forum search does and returns 20 posts per page, newest first.
        Use the 'prev' and 'next' links in '_metadata' to move between pages; 'total' is counted on the first page and carried over by these links.
        This selection is standalone and cannot be used together with other selections.
        Limited to 20 searches per minute per player; error 5 is returned once the limit is reached.
        The 'name' parameter is the search text. It supports the forum search syntax: '+word' (required), '-word' (excluded) and quoted phrases.
        The 'target' parameter limits the search to posts of one player ID.
        The 'cat' parameter limits the search to one forum category ID.
        Examples:
        - name=test - posts containing 'test'.
        - name=test&target=1 - posts by player 1 containing 'test'.
        - name=test&target=1&filters=titles - threads by player 1 with 'test' in the title.
        - name=+test -bug - posts containing 'test' but not 'bug'.
        - name="test server" - posts containing the exact phrase 'test server'.
        :param name: Name to search for.
        :param target: Limits the search to posts of one player ID.
        :param forum_filters: Which posts to search. Default is 'all'.
        :param forum_category: Limits the search to one forum category ID.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param cursor: Opaque cursor from the pagination links.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/forum/search", build_params(self.get_search, locals()))

    async def get_thread(self, thread_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get specific thread details.
        API key (Public).
        Contains details of a thread including topic content and poll (if any).
        :param thread_id: Thread id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/forum/thread", build_params(self.get_thread, locals()))

    async def get_threads(self, category_ids: list[int] = None, limit: int = 100, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get threads across all forum categories or for specific public forum category or categories.
        API key (Public).
        :param category_ids: Category id or a list of category ids.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/forum/threads", build_params(self.get_threads, locals()))

    async def get_lookup(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all available forum selections.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/forum/lookup", build_params(self.get_lookup, locals()))

    async def get_timestamp(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get current server time.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/forum/timestamp", build_params(self.get_timestamp, locals()))

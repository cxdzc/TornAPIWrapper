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
from ..type_hints import SortOptions, MrktBazaarCatOptions, MrktItemBonusOptions, MrktAuctionHouseCatOptions

if TYPE_CHECKING:
    from ..client_async import TornAPIWrapperAsync

class Market:
    """
    Market API endpoints.
    """

    def __init__(self, api: TornAPIWrapperAsync):
        self.api = api

    async def get_auctionhouselisting(self, listing_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get specific item auction house listings.
        API key (Public).
        Ongoing listings are returned from the cached and delayed ongoing listings.
        :param listing_id: Listing id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/auctionhouselisting", build_params(self.get_auctionhouselisting, locals()))

    async def get_auctionhouse(self, item_id: int = None, auction_category: MrktAuctionHouseCatOptions = "complete", limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get auction house listings or specific item auction house listings.
		API key (Public).
		:param item_id: Item id.
		:param auction_category: Listings category, defaults to complete.
		:param limit: Number of results to return.
		:param sort: Sorted by the greatest timestamps.
		:param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
		:param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
		:param timestamp: Timestamp to bypass cache.
		:param comment: Comment for your tool/service/bot/website to be visible in the logs.
		:return: API response data.
		:rtype: dict
		"""
        return await self.api.request("/market/auctionhouse", build_params(self.get_auctionhouse, locals()))

    async def get_bazaar(self, item_id: int = None, bazaar_category: MrktBazaarCatOptions = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get bazaar directory or specialized bazaar directory.
        API key (Public).
        The default response is of type 'BazaarWeekly', but if a category is chosen, the response will be of type 'BazaarSpecialized'.
        :param item_id: Item id.
        :param bazaar_category: Category of specialized bazaars returned.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/bazaar", build_params(self.get_bazaar, locals()))

    async def get_itemmarket(self, item_id: int, bonus: MrktItemBonusOptions = None, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get item market listings.
        API key (Public).
        :param item_id: Item id.
        :param bonus: Used to filter weapons with a specific bonus.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/itemmarket", build_params(self.get_itemmarket, locals()))

    async def get_itemhistory(self, item_id: int, limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get item price and circulation history.
        API key (Public).
        Returns the daily average sale price and circulation of an item, one entry per day, as used for the item value and circulation graphs.
        :param item_id: Item id.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/itemhistory", build_params(self.get_itemhistory, locals()))

    async def get_properties(self, property_type_id: int, limit: int = 20, offset: int = 0, sort: SortOptions = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get properties market listings.
        API key (Public).
        :param property_type_id: Property type id.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param sort: Sorted by the greatest timestamps.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/properties", build_params(self.get_properties, locals()))

    async def get_pointsmarket(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get points market listings.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/pointsmarket", build_params(self.get_pointsmarket, locals()))


    async def get_pointshistory(self, limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get points price and circulation history.
        API key (Public).
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/pointshistory", build_params(self.get_pointshistory, locals()))

    async def get_rentals(self, property_type_id: int, limit: int = 20, offset: int = 0, sort: SortOptions = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get properties rental listings.
        API key (Public).
        :param property_type_id: Property type id.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param sort: Sorted by the greatest timestamps.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/rentals", build_params(self.get_rentals, locals()))

    async def get_lookup(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all available market selections.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/lookup", build_params(self.get_lookup, locals()))

    async def get_timestamp(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get current server time.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/market/timestamp", build_params(self.get_timestamp, locals()))
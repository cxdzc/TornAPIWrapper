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
from ..type_hints import SortOptions, TornFactionHofCatOptions, TornHofCatOptions, TornItemsCatOptions

if TYPE_CHECKING:
    from ..client_async import TornAPIWrapperAsync

class Torn:
    """
    Torn API endpoints.
    """
    def __init__(self, api: TornAPIWrapperAsync):
        self.api = api

    async def get_attacklog(self, attack_log_id: str, striptags: bool = True, offset: int = 0, sort: SortOptions = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get attack log details.
        API key (Public).
        :param attack_log_id: Code of the attack log. E.g. d51ad4fe6be884b309b142e2d1d4f807.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param offset: Offset used for paging.
        :param sort: Sorted by the greatest timestamps.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/attacklog", build_params(self.get_attacklog, locals()))

    async def get_bank(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get current bank rates.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/bank", build_params(self.get_bank, locals()))

    async def get_bounties(self, limit: int = 100, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get bounties.
        API key (Public).
        :param limit: Number of results to return.
        :param offset: Offset used for paging.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/bounties", build_params(self.get_bounties, locals()))

    async def get_calendar(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get calendar information.
        API key (Public).
        Get the details about competitions & events in the running year.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/calendar", build_params(self.get_calendar, locals()))

    async def get_cards(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get casino playing cards.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/cards", build_params(self.get_cards, locals()))

    async def get_cityshops(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get city shops stock information.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/cityshops", build_params(self.get_cityshops, locals()))

    async def get_companies(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all companies details.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/companies", build_params(self.get_companies, locals()))

    async def get_crimes(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get crimes information.
        API key (Public).
        Return the details about released crimes.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/crimes", build_params(self.get_crimes, locals()))

    async def get_education(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get education information.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/education", build_params(self.get_education, locals()))

    async def get_elimination(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get current standings for all elimination teams.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/elimination", build_params(self.get_elimination, locals()))

    async def get_eliminationteam(self, team_id: int, limit: int = 100, offset: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get players in a specific elimination team.
        API key (Public).
        :param team_id: Elimination team id.
        :param limit: Number of results to return.
        :param offset: Offset used for paging.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/eliminationteam", build_params(self.get_eliminationteam, locals()))

    async def get_factionhof(self, leaderboard_category: TornFactionHofCatOptions, limit: int = 100, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get faction hall of fame positions for a specific category.
        API key (Public).
        :param leaderboard_category: Leaderboards category.
        :param limit: Number of results to return.
        :param offset: Offset used for paging.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/factionhof", build_params(self.get_factionhof, locals()))

    async def get_factiontree(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get full faction tree.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/factiontree", build_params(self.get_factiontree, locals()))

    async def get_gyms(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all gyms.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/gyms", build_params(self.get_gyms, locals()))

    async def get_halloween(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get Halloween basket upgrades.
        API key (Minimal).
        Returns the list of available Halloween basket upgrades with their benefits, treats cost and unlock requirement.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/halloween", build_params(self.get_halloween, locals()))

    async def get_honors(self, honor_ids: list[int] = None, limit: int = 20, offset: int = 0, sort: SortOptions = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all honors or specific honors.
        API key (Public).
        :param honor_ids: Honor id or a list of honor ids.
        :param limit: Number of results to return.
        :param offset: Offset used for paging.
        :param sort: Sorted by the greatest timestamps.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/honors", build_params(self.get_honors, locals()))

    async def get_hof(self, leaderboard_category: TornHofCatOptions, limit: int = 100, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get player hall of fame positions for a specific category.
        API key (Public).
        :param leaderboard_category: Leaderboards category.
        :param limit: Number of results to return.
        :param offset: Offset used for paging.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/hof", build_params(self.get_hof, locals()))

    async def get_itemammo(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get information about ammo.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/itemammo", build_params(self.get_itemammo, locals()))

    async def get_itemdetails(self, item_ids: list[int], timestamp: int = None, comment: str = None) -> dict:
        """
        Get details for specific item(s).
        API key (Public).
        :param item_ids: Item uid or a list of item uids (comma separated), 25 uids maximum.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/itemdetails", build_params(self.get_itemdetails, locals()))

    async def get_itemmods(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get information about weapon upgrades.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/itemmods", build_params(self.get_itemmods, locals()))

    async def get_itemstats(self, item_ids: list[int], timestamp: int = None, comment: str = None) -> dict:
        """
        Get specific item(s) stats.
        API key (Public).
        :param item_ids: Item uid or a list of item uids (comma separated), 25 uids maximum.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/itemstats", build_params(self.get_itemstats, locals()))

    async def get_items(self, item_ids: list[int] = None, item_category: TornItemsCatOptions = None, sort: SortOptions = "ASC", timestamp: int = None, comment: str = None) -> dict:
        """
        Get information about items.
        API key (Public).
        Default category is 'All'.
        Details are not populated when requesting the category 'All'.
        Specific Items - Details are always populated when available.
        :param item_ids: Item id or a list of item ids.
        :param item_category: Item category type.
        :param sort: Sort rows from newest to oldest. Default ordering is ascending.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/items", build_params(self.get_items, locals()))

    async def get_logcategories(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get available log categories.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/logcategories", build_params(self.get_logcategories, locals()))

    async def get_logtypes(self, log_category_id_torn: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get available log categories or available log ids for a specific log category.
        API key (Public).
        :param log_category_id_torn: Log category id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/logtypes", build_params(self.get_logtypes, locals()))

    async def get_medals(self, medals_ids: list[int] = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all medals or specific medals.
        API key (Public).
        :param medals_ids: Medal id or a list of medal ids.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/medals", build_params(self.get_medals, locals()))

    async def get_merits(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all merits.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/merits", build_params(self.get_merits, locals()))

    async def get_museum(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all museum sets.
        API key (Public).
        :param timestamp: Timestamp to bypass cache or get the data in specific point in time.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/museum", build_params(self.get_museum, locals()))

    async def get_organizedcrimes(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get organized crimes information.
        API key (Public).
        Return the details about released faction organized crimes.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/organizedcrimes", build_params(self.get_organizedcrimes, locals()))

    async def get_pokertables(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get active poker tables.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/pokertables", build_params(self.get_pokertables, locals()))

    async def get_properties(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get properties details.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/properties", build_params(self.get_properties, locals()))

    async def get_rankedwartemplates(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all ranked war modes and rules.
        API key (Public).
        Lists every mode and special rule a ranked war can have. The names match the 'mode' and 'rules' values of the 'template' object returned by the faction ranked war selections.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/rankedwartemplates", build_params(self.get_rankedwartemplates, locals()))

    async def get_rockpaperscissors(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get rock paper scissors competition stats.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/rockpaperscissors", build_params(self.get_rockpaperscissors, locals()))

    async def get_searchforcash(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get search for cash crime statuses.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/searchforcash", build_params(self.get_searchforcash, locals()))

    async def get_shoplifting(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get shoplifting crime statuses
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/shoplifting", build_params(self.get_shoplifting, locals()))

    async def get_stats(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get daily city stats.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/stats", build_params(self.get_stats, locals()))

    async def get_stocks(self, stock_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all stocks or specific stock with chart history.
        API key (Public).
        :param stock_id: Stock id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/stocks", build_params(self.get_stocks, locals()))

    async def get_subcrimes(self, crime_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get Subcrimes information.
        API key (Public).
        Return the details about possible actions for a specific crime.
        :param crime_id: Crime id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/subcrimes", build_params(self.get_subcrimes, locals()))

    async def get_territory(self, territory_ids: list[str] = None, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get territory details.
        API key (Public).
        :param territory_ids: Specific territory id or a list of territory ids.
        :param limit: Number of results to return.
        :param offset: Offset used for paging.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/territory", build_params(self.get_territory, locals()))

    async def get_lookup(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all available torn selections.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/lookup", build_params(self.get_lookup, locals()))

    async def get_timestamp(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get current server time.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/torn/timestamp", build_params(self.get_timestamp, locals()))
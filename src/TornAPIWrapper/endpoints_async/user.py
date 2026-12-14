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
from ..type_hints import SortOptions, RaceCatOptions, UserListCatOptions, AttackFiltersOptions, \
    UserPropertiesFiltersOptions, ReportCatOptions, UserPrsnlStatsCatOptions, UserPrsnlStatsStatOptions, \
    UserTradeCatOptions, UserInventoryCatOptions, DisplayBazaarCatOptions, \
    UserAuctionHouseCatOptions, UserMedalsCatOptions, UserHonorCatOptions, DefaultSortByOptions

if TYPE_CHECKING:
    from ..client_async import TornAPIWrapperAsync

class User:
    """
    User API endpoints.
    """

    def __init__(self, api: TornAPIWrapperAsync):
        self.api = api

    async def get_ammo(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your ammo information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/ammo", build_params(self.get_ammo, locals()))

    async def get_attacks(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", limit: int = 100, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your detailed attacks.
        API key (Limited).
        :param attack_filters: It's possible to use this query parameter to only get incoming or outgoing attacks / revives. If not specified, this selection will return both incoming and outgoing attacks / revives. 'idFilter' is deprecated: it's replaced with the 'sortby=id' query parameter and will be removed on 1st of July 2027.
        :param sortby: Field used for the sort, from & to query parameters. With id, from & to are ids instead of timestamps.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/attacks", build_params(self.get_attacks, locals()))

    async def get_attacksfull(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", limit: int = 1000, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your simplified attacks.
        API key (Limited).
        :param attack_filters: It's possible to use this query parameter to only get incoming or outgoing attacks / revives. If not specified, this selection will return both incoming and outgoing attacks / revives. 'idFilter' is deprecated: it's replaced with the 'sortby=id' query parameter and will be removed on 1st of July 2027.
        :param sortby: Field used for the sort, from & to query parameters. With id, from & to are ids instead of timestamps.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/attacksfull", build_params(self.get_attacksfull, locals()))

    async def get_auctionhouse(self, auction_category: UserAuctionHouseCatOptions = "all", limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your auction house listings.
        API key (Limited).
        Returns your item listings ordered by their end time.
        :param auction_category: Listings category, defaults to all.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/auctionhouse", build_params(self.get_auctionhouse, locals()))

    async def get_bars(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your bars information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/bars", build_params(self.get_bars, locals()))

    async def get_bazaar(self, bazaar_category: DisplayBazaarCatOptions = "All", limit: int = 20, sort: SortOptions = "ASC", offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your bazaar.
        API key (Limited).
        Item details are included only for the Primary, Secondary, Melee and Defensive categories.
        The 'All' category returns every item unless a limit is given.
        Identical items are grouped into one row with their uids listed; limit and offset count individual items.
        :param bazaar_category: Items category, defaults to All.
        :param offset: Number of rows to skip before returning results.
        :param limit: Number of results to return.
        :param sort: Sort by item name.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/bazaar", build_params(self.get_bazaar, locals()))

    async def get_basic(self, user_id: int = None, striptags: bool = True, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your basic profile information or for a specific user.
        API key (Public).
        :param user_id: User id or user discord id.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/basic", build_params(self.get_basic, locals()))

    async def get_battlestats(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your battlestats.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/battlestats", build_params(self.get_battlestats, locals()))

    async def get_bounties(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get bounties placed on you or for a specific user.
        API key (Public).
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/bounties", build_params(self.get_bounties, locals()))

    async def get_calendar(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your calendar events start time.
        API key (Minimal).
        Only available to yourself.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/calendar", build_params(self.get_calendar, locals()))

    async def get_casino(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your casino streak & tokens.
        API key (Limited).
        Only available to yourself.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/casino", build_params(self.get_casino, locals()))

    async def get_competition(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your competition information or for a specific player.
        API key (Public).
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/competition", build_params(self.get_competition, locals()))

    async def get_cooldowns(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your cooldowns information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/cooldowns", build_params(self.get_cooldowns, locals()))

    async def get_crimes(self, crime_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your crime statistics.
        API key (Minimal).
        Return the details and statistics about for a specific crime.
        :param crime_id: Crime id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/crimes", build_params(self.get_crimes, locals()))

    async def get_criminalrecord(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your criminal record or for a specific player.
        API key (Public).
        UserCriminalRecordV1 is returned only for players who have not yet migrated to Crimes 2.0.
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/criminalrecord", build_params(self.get_criminalrecord, locals()))

    async def get_discord(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your discord information or for a specific user.
        API key (Public).
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/discord", build_params(self.get_discord, locals()))

    async def get_display(self, user_id: int = None, display_category: DisplayBazaarCatOptions = "All", limit: int = 20, sort: SortOptions = "ASC", offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your display case or for a specific player.
        API key (Public).
        Item details are included only for the Primary, Secondary, Melee and Defensive categories.
        The 'All' category returns every item unless a limit is given.
        Identical items are grouped into one row with their uids listed; limit and offset count individual items.
        :param user_id: User id or user discord id.
        :param display_category: Items category, defaults to All.
        :param offset: Number of rows to skip before returning results.
        :param limit: Number of results to return.
        :param sort: Sort by item name.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/display", build_params(self.get_display, locals()))

    async def get_education(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your education information.
        API key (Public).
        The response contains a list of complete eduactions and of a current education (if any).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/education", build_params(self.get_education, locals()))

    async def get_enlistedcars(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your enlisted cars.
        API key (Minimal).
        Returns a list of all user enlisted cars.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/enlistedcars", build_params(self.get_enlistedcars, locals()))

    async def get_equipment(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your equipment & clothing.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/equipment", build_params(self.get_equipment, locals()))

    async def get_events(self, striptags: bool = False, limit: int = 20, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your events.
        API key (Limited).
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param limit: Number of results to return.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/events", build_params(self.get_events, locals()))

    async def get_faction(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction information or for a specific player.
        API key (Public).
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/faction", build_params(self.get_faction, locals()))

    async def get_forumfeed(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get updates on your threads and posts.
        API key (Minimal).
        This selection returns data visible in 'Feed' section on forum page. Feed is sorted by timestamp descending. Only a maximum of 100 rows are returned.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/forumfeed", build_params(self.get_forumfeed, locals()))

    async def get_forumfriends(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get updates on your friends' activity.
        API key (Minimal).
        This selection returns data visible in 'Friends' section on forum page. Feed is sorted by timestamp descending. Only a maximum of 100 rows are returned.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/forumfriends", build_params(self.get_forumfriends, locals()))

    async def get_forumposts(self, user_id: int = None, striptags: bool = True, limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your posts or for a specific player.
        API key (Public).
        Returns 20 posts per page.
        :param user_id: User id or user discord id.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/forumposts", build_params(self.get_forumposts, locals()))

    async def get_forumsubscribedthreads(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get updates on threads you subscribed to.
        API key (Minimal).
        This selection returns data visible in 'Subscribed Threads' section on forum page. Threads are sorted in the same way as on site.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/forumsubscribedthreads", build_params(self.get_forumsubscribedthreads, locals()))

    async def get_forumthreads(self, user_id: int = None, limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your threads or for a specific player.
        API key (Public).
        Returns up to 100 threads per page. The field 'new_posts' is also available, indicating the amount of unread posts with a Minimum API key (or higher).
        Specific Player - When requesting data for the key owner, a field 'new_posts' is also available, indicating the amount of unread posts. Minimum API key is required for that.
        :param user_id: User id or user discord id.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/forumthreads", build_params(self.get_forumthreads, locals()))

    async def get_gym(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your currently active gym.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/gym", build_params(self.get_gym, locals()))

    async def get_halloween(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your Halloween treats information.
        API key (Minimal).
        Returns your current and cumulative treats and the IDs of basket upgrades you have unlocked.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/halloween", build_params(self.get_halloween, locals()))

    async def get_hof(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your hall of fame rankings or for a specific player.
        API key (Public).
        When requesting selection with Limited, Full or Custom key, battle_stats selection will be populated.
        Specific Player - The battle_stats selection will be populated only when requesting selection with Limited, Full or Custom key and for yourself.
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/hof", build_params(self.get_hof, locals()))

    async def get_honors(self, honors_category: UserHonorCatOptions = "all", timestamp: int = None, comment: str = None) -> dict:
        """
        Get your honors.
        API key (Minimal).
        By default (category 'all'), only your achieved honors are returned as 'UserHonorsResponse'.
        When a specific category is requested, all honors of that category are returned as 'UserHonorsDetailedResponse', including the ones you have not achieved yet.
        The 'latest' category returns your 36 most recently achieved honors.
        :param honors_category: Honors category, defaults to all.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/honors", build_params(self.get_honors, locals()))

    async def get_icons(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your icons information or for a specific player.
        API key (Public).
        When requesting data for yourself with 'Custom', 'Limited' or 'Full' access keys, the response will be of type UserIconPrivate, otherwise UserIconPublic.
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/icons", build_params(self.get_icons, locals()))

    async def get_inventory(self, inventory_category: UserInventoryCatOptions, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your inventory.
        API key (Limited).
        Cached selection (1 hour per category).
        :param inventory_category: Items category.
        :param offset: Number of rows to skip before returning results.
        :param limit: Number of results to return.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/inventory", build_params(self.get_inventory, locals()))

    async def get_itemmarket(self, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your item market listings for a specific item.
        API key (Limited).
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/itemmarket", build_params(self.get_itemmarket, locals()))

    async def get_itemmods(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your information about available item mods.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/itemmods", build_params(self.get_itemmods, locals()))

    async def get_job(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your job information or for a specific player.
        API key (Public).
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/job", build_params(self.get_job, locals()))

    async def get_jobpoints(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your jobpoints.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/jobpoints", build_params(self.get_jobpoints, locals()))

    async def get_jobranks(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your starter job positions.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/jobranks", build_params(self.get_jobranks, locals()))

    async def get_list(self, list_category: UserListCatOptions, striptags: bool = True, limit: int = 50, offset: int = None, sort: SortOptions = "ASC", timestamp: int = None, comment: str = None) -> dict:
        """
        Get your friends, enemies or targets list.
        API key (Limited).
        :param list_category: Select list type.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param sort: Sort rows from newest to oldest.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/list", build_params(self.get_list, locals()))

    async def get_log(self, log_id: list[int] = None, log_category_id: int = None, target_id: int = None, limit: int = 20, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your logs.
        API key (Full).
        It's possible to pass a list of log ids or a log category id.
        :param log_id: Log ids.
        :param log_category_id: Log category id.
        :param target_id: Get logs where you interacted with a specific player by passing their player ID.
        :param limit: Number of results to return.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/log", build_params(self.get_log, locals()))

    async def get_medals(self, user_id: int = None, medal_category: UserMedalsCatOptions = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your medals or for a specific player.
        API key (Public).
        General:
        - By default (category 'all'), only your achieved medals are returned as 'UserMedalsResponse'.
        - When a specific category is requested, all medals of that category are returned as 'UserMedalsDetailedResponse', including the ones you have not achieved yet, with your progress towards them. This requires a minimal access key.
        - The 'latest' category returns your 30 most recently achieved medals.
        Specific User:
         - Returns only highest medal in each category (just like profiles on site).
        :param user_id: User id or user discord id.
        :param medal_category: Medals category, defaults to all.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/medals", build_params(self.get_medals, locals()))

    async def get_merits(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your merits.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/merits", build_params(self.get_merits, locals()))

    async def get_messages(self, limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your messages.
        API key (Limited).
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/messages", build_params(self.get_messages, locals()))

    async def get_missions(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your current missions information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/missions", build_params(self.get_missions, locals()))

    async def get_money(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your current wealth.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/money", build_params(self.get_money, locals()))

    async def get_newevents(self, striptags: bool = False, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your unseen events.
        API key (Limited).
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/newevents", build_params(self.get_newevents, locals()))

    async def get_networth(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your networth.
        API key (Limited).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/networth", build_params(self.get_networth, locals()))

    async def get_newmessages(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your unseen messages.
        API key (Limited).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/newmessages", build_params(self.get_newmessages, locals()))

    async def get_notifications(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your notifications.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/notifications", build_params(self.get_notifications, locals()))

    async def get_organizedcrime(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your current ongoing organized crime.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/organizedcrime", build_params(self.get_organizedcrime, locals()))

    async def get_organizedcrimes(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get available slots for organized crimes with status 'Recruiting'.
        API key (Minimal).
        Unlike 'faction' -> 'crimes', this selection only shows empty slots, and only for crimes with the 'Recruiting' status.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/organizedcrimes", build_params(self.get_organizedcrimes, locals()))

    async def get_perks(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your current perks.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/perks", build_params(self.get_perks, locals()))

    async def get_personalstats(self, user_id: int = None, stat_category: UserPrsnlStatsCatOptions = None, stat_keys: list[UserPrsnlStatsStatOptions] = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your personal stats or for a specific user.
        API key (Public).
         - UserPersonalStatsFull is returned only when this selection is requested with Limited, Full or Custom key access key.
         - UserPersonalStatsFullPublic is returned when the requested category is 'all'.
         - UserPersonalStatsPopular is returned when the requested category is 'popular'. Please try to use UserPersonalStatsPopular over UserPersonalStatsFullPublic wherever possible in order to reduce the server load.
         - Otherwise, UserPersonalStatsCategory is returned for the matched category.
         - Historical stats can be fetched via 'stat' query parameter. It's only possible to pass up to 10 historical stats at once (the rest is trimmed). When requesting historical stats the response will be of type UserPersonalStatsHistoric.
         - Use 'timestamp' query parameter to get historical stats at the certain point in time. It's possible some historical stats didn't exist at the given timestamp, and for such stats you will not receive anything back.
        Specific Player:
         - It's possible to request specific stats via 'stat' parameter. In this case the response will vary depending on the stats requested. Private stats are still available only to the key owner (with Limited or higher key).
         - Additionally, historical stats can also be fetched via 'stat' query parameter, but 'timestamp' parameter must be provided as well. It's only possible to pass up to 10 historical stats at once (the rest is trimmed). When requesting historical stats the response will be of type UserPersonalStatsHistoric.
        :param user_id: User id or user discord id.
        :param stat_category: Personal stat category.
        :param stat_keys: Stat names (10 maximum). Used to fetch historical stat values.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/personalstats", build_params(self.get_personalstats, locals()))

    async def get_profile(self, user_id: int = None, striptags: bool = True, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your profile information or for a specific player.
        API key (Public).
        :param user_id: User id or user discord id.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/profile", build_params(self.get_profile, locals()))

    async def get_properties(self, user_id: int = None, property_filters: UserPropertiesFiltersOptions = None, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your own properties or for a specific user.
        API key (Public).
        Extended responses are available when requesting the data with Limited or higher access keys.
        Specific Player - Extended responses are available when requesting the data with Limited or higher access keys for yourself or your spouse.
        :param user_id: User id or user discord id.
        :param property_filters: It's possible to use this query parameter to filter properties by the key owner or their spouse.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/properties", build_params(self.get_properties, locals()))

    async def get_property(self, user_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your current property or for a specific user.
        API key (Public).
        :param user_id: User id or user discord id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/property", build_params(self.get_property, locals()))

    async def get_races(self, race_category: RaceCatOptions = None, limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get user races.
        API key (Minimal).
        :param race_category: Category of races returned.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/races", build_params(self.get_races, locals()))

    async def get_racingrecords(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your current racing records.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/racingrecords", build_params(self.get_racingrecords, locals()))

    async def get_refills(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your refills information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/refills", build_params(self.get_refills, locals()))

    async def get_reports(self, report_category: ReportCatOptions = None, target_id: int = None, limit: int = 20, offset: int = 0, sort: SortOptions = "DESC", timestamp: int = None, comment: str = None) -> dict:
        """
        Get your reports.
        API key (Limited).
        The limit is set to 25 when requesting any category other than 'stats'.
        When requesting the 'stats' category, limit can be increased up to 100.
        :param report_category: Used to filter reports with a specific type.
        :param target_id: Get reports for a specific player by passing their player ID.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param sort: Sorted by the greatest timestamps.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/reports", build_params(self.get_reports, locals()))

    async def get_revives(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", striptags: bool = True, limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your detailed revives.
        API key (Minimal).
        :param attack_filters: It's possible to use this query parameter to only get incoming or outgoing attacks / revives. If not specified, this selection will return both incoming and outgoing attacks / revives. 'idFilter' is deprecated: it's replaced with the 'sortby=id' query parameter and will be removed on 1st of July 2027.
        :param sortby: Field used for the sort, from & to query parameters. With id, from & to are ids instead of timestamps.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/revives", build_params(self.get_revives, locals()))

    async def get_revivesfull(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", striptags: bool = True, limit: int = 20, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your simplified revives.
        API key (Minimal).
        :param attack_filters: It's possible to use this query parameter to only get incoming or outgoing attacks / revives. If not specified, this selection will return both incoming and outgoing attacks / revives. 'idFilter' is deprecated: it's replaced with the 'sortby=id' query parameter and will be removed on 1st of July 2027.
        :param sortby: Field used for the sort, from & to query parameters. With id, from & to are ids instead of timestamps.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/revivesFull", build_params(self.get_revivesfull, locals()))

    async def get_skills(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your skills.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/skills", build_params(self.get_skills, locals()))

    async def get_search(self, user_name: str = None, filters: list[str] = None, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Search users by name or other criteria.
        API key (Public).
        This selection is standalone and cannot be used together with other selections.
        It's always limited to return just 25 records.
        :param user_name: The user's name you would like to search for.
        :param filters: A filtering query parameter allowing a comma-separated list of filters.
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/search", build_params(self.get_search, locals()))

    async def get_snapshot(self, timestamp: int = None, comment: str = None) -> str:
        """
        Get daily active players snapshot CSV.
        API key (Public).
        Returns a CSV daily snapshot of active players.
        This selection is standalone and cannot be used together with other selections.
        CSV columns: id, name, gender, signed_up, level, rank, donator, faction, company, job, spouse, display_case, bazaar, fed, fed_reason, time_played, awards
        :param timestamp: Timestamp to bypass cache or get the data in specific point in time.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: str
        """
        return await self.api.request("/user/snapshot", build_params(self.get_snapshot, locals()))

    async def get_stocks(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your stocks.
        API key (Limited).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/stocks", build_params(self.get_stocks, locals()))

    async def get_trades(self, trade_category: UserTradeCatOptions = "ongoing", limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your trades.
        API key (Limited).
        When requesting 'ongoing' trades (default), limit/offset/sort are not being used.
        :param trade_category: Category of trades returned.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/trades", build_params(self.get_trades, locals()))

    async def get_trade(self, trade_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your detailed trade.
        API key (Limited).
        Only possible to get trades you participated in.
        :param trade_id: Trade id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/trade", build_params(self.get_trade, locals()))

    async def get_travel(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your travel information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/travel", build_params(self.get_travel, locals()))

    async def get_travelinventory(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your travel inventory capacity.
        API key (Limited).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/travelinventory", build_params(self.get_travelinventory, locals()))

    async def get_virus(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your virus information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/virus", build_params(self.get_virus, locals()))

    async def get_weaponexp(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your weapon experience information.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/weaponexp", build_params(self.get_weaponexp, locals()))

    async def get_workstats(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your working stats.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/workstats", build_params(self.get_workstats, locals()))

    async def get_lookup(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all available user selections.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/lookup", build_params(self.get_lookup, locals()))

    async def get_timestamp(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get current server time.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/user/timestamp", build_params(self.get_timestamp, locals()))
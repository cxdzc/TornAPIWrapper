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
from ..type_hints import SortOptions, FacScopeCatOptions, AttackFiltersOptions, FacContributorsStatOptions, \
    FacCrimesCatOptions, FacCrimesSortByOptions, FacNewsCatOptions, ReportCatOptions, FacWarChainsCatOptions, \
    FacInventoryCatOptions, DefaultSortByOptions

if TYPE_CHECKING:
    from ..client_async import TornAPIWrapperAsync

class Faction:
    """
    Faction API endpoints.
    """

    def __init__(self, api: TornAPIWrapperAsync):
        self.api = api

    async def get_applications(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's applications.
        Requires faction API access permissions.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/applications", build_params(self.get_applications, locals()))

    async def get_attacks(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's detailed attacks.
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
        return await self.api.request("/faction/attacks", build_params(self.get_attacks, locals()))

    async def get_attacksfull(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", limit: int = 1000, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's simplified attacks.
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
        return await self.api.request("/faction/attacksfull", build_params(self.get_attacksfull, locals()))

    async def get_balance(self, balance_category: FacScopeCatOptions = "current", timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's & member's balance details.
        Requires faction API access permissions.
        API key (Limited).
        :param balance_category: By default, this selection will return only current faction's member balances, and the option 'all' will return all current members balances + additionally those of ex-members which do have money or points on their balance.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/balance", build_params(self.get_balance, locals()))

    async def get_basic(self, faction_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's basic details or a faction's basic details.
        API key (Public).
        The 'is_enlisted' value will be populated if you have API faction permissions (with custom, limited or full access keys), otherwise it will be set as null.
        Specific Faction - The 'is_enlisted' value will be populated if you're requesting data for your faction and have faction permissions (with custom, limited or full access keys), otherwise it will be set as null.
        :param faction_id: Faction id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/basic", build_params(self.get_basic, locals()))

    async def get_chain(self, faction_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's current chain or a specific faction.
        API key (Public).
        :param faction_id: Faction id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/chain", build_params(self.get_chain, locals()))

    async def get_chains(self, faction_id: int = None, limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get a list of completed chains for your faction or a specific faction.
        API key (Public).
        :param faction_id: Faction id.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/chains", build_params(self.get_chains, locals()))

    async def get_chainreport(self, chain_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get the latest chain report for your faction or a specific faction.
        API key (Public).
        This includes currently ongoing chains.
        Specifc Faction - Chain reports for ongoing chains are available only for your own faction.
        :param chain_id: Chain id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/chainreport", build_params(self.get_chainreport, locals()))

    async def get_contributors(self, stat_key: FacContributorsStatOptions, contributors_category: FacScopeCatOptions = "current", timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's challenge contributors.
        Requires faction API access permissions.
        API key (Public).
        :param stat_key: Get contributors for this field.
        :param contributors_category: By default, this selection will return only current faction's member contributions, and the option 'all' will return all contributors.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/contributors", build_params(self.get_contributors, locals()))

    async def get_crimeexp(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction members crime experience.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/crimeexp", build_params(self.get_crimeexp, locals()))

    async def get_crimes(self, crimes_category: FacCrimesCatOptions = "all", sortby: FacCrimesSortByOptions = None, limit: int = 20, offset: int = 0, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's organized crimes.
        Requires faction API access permissions.
        API key (Minimal).
        It's possible to get older entries either by timestamp range (from, to) or with offset.
        Crimes are ordered depending on the category chosen:
         - For categories 'all' & 'available', the ordering field is 'created_at'.
         - For categories 'successful', 'failed' & 'completed', the ordering field is 'executed_at'.
         - For categories 'recruiting' & 'expired', the ordering field is 'expired_at'.
         - For category 'planning', the ordering field is 'ready_at'.
        :param crimes_category: Category of organized crimes returned. Category 'available' includes both 'recruiting' & 'planning', and category 'completed' includes both 'successful' & 'failure'.
        :param sortby: Field used for the sort, from & to query parameters. If not specified, the field will default to the category sorting as described above.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/crimes", build_params(self.get_crimes, locals()))

    async def get_crime(self, crime_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get a specific organized crime.
        API key (Minimal).
        :param crime_id: Crime id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/crime", build_params(self.get_crime, locals()))

    async def get_dirtybombs(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all dirty bombs.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/dirtybombs", build_params(self.get_dirtybombs, locals()))

    async def get_headlines(self, striptags: bool = False, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's news ticker headlines.
        API key (Minimal).
        Returns the headlines currently shown in your faction's news ticker. 'importance' is 'urgent' for headlines marked as urgent
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/headlines", build_params(self.get_headlines, locals()))

    async def get_hof(self, faction_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get the hall of fame rankings for your faction or a specific faction.
        API key (Public).
        :param faction_id: Faction id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/hof", build_params(self.get_hof, locals()))

    async def get_inventory(self, armory_category: FacInventoryCatOptions, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's inventory items.
        API key (Limited).
        Cached selection (1 hour, all items cached at once).
        :param armory_category: Armory category.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/inventory", build_params(self.get_inventory, locals()))

    async def get_members(self, faction_id: int = None, striptags: bool = True, timestamp: int = None, comment: str = None) -> dict:
        """
        Get a list of members for your faction or a specific faction.
        API key (Public).
        The 'revive_setting' value will be populated (not Unknown) if you have faction permissions (with custom, limited or full access keys), otherwise it will be set as 'Unknown'.
        Specific Faction - The 'revive_setting' value will be populated (not Unknown) if you're requesting data for your own faction and have faction permissions (with custom, limited or full access keys), otherwise it will be set as 'Unknown'.
        :param faction_id: Faction id.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/members", build_params(self.get_members, locals()))

    async def get_news(self, news_category: FacNewsCatOptions, striptags: bool = False, limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's news details.
        Requires faction API access permissions.
        API key (Minimal).
        It is possible to pass up to 10 categories at the time.
        :param news_category: News category type.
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
        return await self.api.request("/faction/news", build_params(self.get_news, locals()))

    async def get_ochistory(self, crime_id: int, striptags: bool = True, timestamp: int = None, comment: str = None) -> dict:
        """
        Get the history of a specific organized crime.
        API key (Limited).
        Only available for organized crimes of your current faction. Entries are ordered from newest to oldest, limited to the latest 500.
        The 'details' field depends on the 'action':
        -'Joined', 'Left' & 'Kicked' return 'FactionOcHistoryRoleDetails'.
        -'RoleChanged' returns 'FactionOcHistoryRoleChangeDetails'.
        -'Spawned' returns 'FactionOcHistorySpawnDetails'.
        -'ItemUsed' & 'ItemLost' return 'FactionOcHistoryItem'.
        -'Jailed' & 'Hospitalized' return 'FactionOcHistoryPunishmentDetails'.
        -'Injured' returns 'FactionOcHistoryInjuryDetails'.
        -'Payout' returns 'FactionOcHistoryPayoutDetails'.
        -'PayoutReceived' returns 'FactionOcHistoryPayoutReceivedDetails'.
        -'Completed', 'Failed' & 'Expired' return null.
        :param crime_id: Crime id.
        :param striptags: Determines if fields include HTML or not ('Hospitalized by user' vs 'Hospitalized by user').
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/ochistory", build_params(self.get_ochistory, locals()))

    async def get_positions(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's positions details.
        Requires faction API access permissions.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/positions", build_params(self.get_positions, locals()))

    async def get_rackets(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get a list of current rackets.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/rackets", build_params(self.get_rackets, locals()))

    async def get_raidreport(self, raid_war_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get raid war details.
        API key (Public).
        :param raid_war_id: Raid war id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/raidreport", build_params(self.get_raidreport, locals()))

    async def get_raids(self, faction_id: int = None, limit: int = 20, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get the raids history for your faction or a specific faction.
        API key (Public).
        :param faction_id: Faction id.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/raids", build_params(self.get_raids, locals()))

    async def get_rankedwars(self, faction_id: int = None, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get the ranked wars history for your faction or a specific faction.
        Requires faction API access permissions.
        API key (Public).
        Use offset to get older results which are always ordered descending.
        :param faction_id: Faction id.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/rankedwars", build_params(self.get_rankedwars, locals()))

    async def get_rankedwarreport(self, ranked_war_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get ranked war details.
        API key (Public).
        :param ranked_war_id: Ranked war id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/rankedwarreport", build_params(self.get_rankedwarreport, locals()))

    async def get_reports(self, report_category: ReportCatOptions = None, target_id: int = None, limit: int = 20, offset: int = 0, sort: SortOptions = "DESC", timestamp: int = None, comment: str = None) -> dict:
        """
        Get faction reports.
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
        return await self.api.request("/faction/reports", build_params(self.get_reports, locals()))

    async def get_revives(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", striptags: bool = True, limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's detailed revives.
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
        return await self.api.request("/faction/revives", build_params(self.get_revives, locals()))

    async def get_revivesfull(self, attack_filters: list[AttackFiltersOptions] = None, sortby: DefaultSortByOptions = "timestamp", striptags: bool = True, limit: int = 1000, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's simplified revives.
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
        return await self.api.request("/faction/revivesFull", build_params(self.get_revivesfull, locals()))

    async def get_search(self, faction_name: str = None, filters: list[str] = None, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict: #1F4A9 endpoint
        """
        Search factions by name or other criteria.
        API key (Public).
        This selection is standalone and cannot be used together with other selections.
        :param faction_name: Name to search for.
        :param filters: A filtering query parameter allowing a comma-separated list of filters.
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/search", build_params(self.get_search, locals()))

    async def get_snapshot(self, timestamp: int = None, comment: str = None) -> str:
        """
        Get daily factions snapshot CSV.
        API key (Public).
        Returns a CSV daily snapshot of factions.
        This selection is standalone and cannot be used together with other selections.
        CSV columns: id, name, tag, tag_image, banner_image, leader_id, co_leader_id, respect, days_old, rank, members, members_max, member_list, recruiting, destroyed_timestamp
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: str
        """
        return await self.api.request("/faction/snapshot", build_params(self.get_snapshot, locals()))

    async def get_stats(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's challenges stats.
        Requires faction API access permissions.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/stats", build_params(self.get_stats, locals()))

    async def get_territory(self, faction_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get a list of territories for your faction or a specific faction.
        API key (Public).
        :param faction_id: Faction id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/territory", build_params(self.get_territory, locals()))

    async def get_territoryownership(self, limit: int = 20, offset: int = 0, timestamp: int = None, comment: str = None) -> dict:
        """
        Get a list territory ownership.
        API key (Public).
        :param limit: Number of results to return.
        :param offset: Number of rows to skip before returning results.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/territoryownership", build_params(self.get_territoryownership, locals()))

    async def get_territorywars(self, faction_id: int = None, limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get the territory wars history for your faction or a specific faction.
        API key (Public).
        :param faction_id: Faction id.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/territorywars", build_params(self.get_territorywars, locals()))

    async def get_territorywarreport(self, territory_war_id: int, timestamp: int = None, comment: str = None) -> dict:
        """
        Get territory war details.
        API key (Public).
        :param territory_war_id: Territory war id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/territorywarreport", build_params(self.get_territorywarreport, locals()))

    async def get_upgrades(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get your faction's upgrades.
        Requires faction API access permissions.
        API key (Minimal).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/upgrades", build_params(self.get_upgrades, locals()))

    async def get_warfarechains(self, warfare_chains_category: FacWarChainsCatOptions = "active", limit: int = 100, sort: SortOptions = "DESC", to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all chains.
        API key (Public).
        By default, active chains are returned.
        :param warfare_chains_category: Specify whether to return active or completed chains.
        :param limit: Number of results to return.
        :param sort: Sorted by the greatest timestamps.
        :param from_: Timestamp that sets the lower limit for the data returned. Data returned will be after this time.
        :param to: Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/warfarechains", build_params(self.get_warfarechains, locals()))

    async def get_warfareraids(self, limit: int = 100, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all raids.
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
        return await self.api.request("/faction/warfareraids", build_params(self.get_warfareraids, locals()))

    async def get_warfareranked(self, limit: int = 100, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all ranked wars.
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
        return await self.api.request("/faction/warfareranked", build_params(self.get_warfareranked, locals()))

    async def get_warfareterritory(self, limit: int = 100, sort: SortOptions = None, to: int = None, from_: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all territory wars.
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
        return await self.api.request("/faction/warfareterritory", build_params(self.get_warfareterritory, locals()))

    async def get_wars(self, faction_id: int = None, timestamp: int = None, comment: str = None) -> dict:
        """
        Get the wars and pacts details for your faction or a specific faction.
        API key (Public).
        :param faction_id: Faction id.
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/wars", build_params(self.get_wars, locals()))

    async def get_lookup(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get all available faction selections.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/lookup", build_params(self.get_lookup, locals()))

    async def get_timestamp(self, timestamp: int = None, comment: str = None) -> dict:
        """
        Get current server time.
        API key (Public).
        :param timestamp: Timestamp to bypass cache.
        :param comment: Comment for your tool/service/bot/website to be visible in the logs.
        :return: API response data.
        :rtype: dict
        """
        return await self.api.request("/faction/timestamp", build_params(self.get_timestamp, locals()))
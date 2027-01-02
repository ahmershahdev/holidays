#  holidays
#  --------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Authors: Vacanza Team and individual contributors (see CONTRIBUTORS file)
#           dr-prodigy <dr.prodigy.github@gmail.com> (c) 2017-2023
#           ryanss <ryanssdev@icloud.com> (c) 2014-2017
#  Website: https://github.com/vacanza/holidays
#  License: MIT (see LICENSE file)

from datetime import date

from holidays.calendars.gregorian import JAN, FEB, MAR, APR, JUN, JUL, AUG, SEP, OCT, NOV, DEC
from holidays.constants import PUBLIC
from holidays.countries.oman import Oman
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class MuscatStockExchange(Oman):
    """Muscat Stock Exchange (MSX) holidays.

    Formerly Muscat Securities Market (MSM). MSX trades from Sunday to Thursday.
    Before 2013, market closures differed from Oman's public holidays. The dates for
    2009-2012 follow the exchange's trading records.

    References:
        * [Sunday-Thursday trading week](https://web.archive.org/web/20261216164159/https://www.khaleejtimes.com/business/working-week-in-oman-in-line-with-global-markets)
        * [Trading Info](https://web.archive.org/web/20261213124529/https://www.msx.om/page.aspx?b1=Trading&b2=Trading-Info&mi=3&ti=Trading-Info)
    """

    country = None  # type: ignore[assignment]
    market = "XMUS"
    parent_entity = Oman
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2009

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, MuscatStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _get_weekend(self, dt: date) -> set[int]:
        return self.weekend

    def _populate_public_holidays(self):
        if self._year >= 2013:
            super()._populate_public_holidays()

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        for dt in tuple(self.keys()):
            if self._is_weekend(dt):
                self.pop(dt)


class XMUS(MuscatStockExchange):
    pass


class MSX(MuscatStockExchange):
    pass


class MuscatStockExchangeStaticHolidays:
    """Muscat Stock Exchange (MSX) special holidays.

    References:
        * [MSX30 trading records](https://web.archive.org/web/20270102122900id_/https://www.msx.om/performance-chart-data.aspx?i=MSX30)
        * [MSM30 historical prices](https://web.archive.org/web/20270102122952/https://countryeconomy.com/stock-exchange/oman?dr=2013-11)
        * [Eid al-Fitr 2011](https://web.archive.org/web/20270102122857/https://www.argaam.com/ar/article/articledetail/id/838949)
        * [April 2019 trading cancellation](https://web.archive.org/web/20261216152508/https://www.omanobserver.om/ampArticle/33867)
        * [Cyclone Shaheen 2021](https://web.archive.org/web/20261213124308/https://timesofoman.com/article/107442-cyclone-shaheen-two-days-holiday-declared-in-oman)
        * [MSX Closure 2021](https://web.archive.org/web/20261213124302/https://www.mubasher.info/news/21256293/)
        * [Weather 2024](https://web.archive.org/web/20261213124306/https://www.omanobserver.om/article/1149504/oman/weather/monday-declared-official-holiday-due-to-weather-conditions)
    """

    # Eid al-Fitr.
    eid_al_fitr = tr("عيد الفطر")

    # Market Closure.
    market_closure = tr("إغلاق السوق")

    special_public_holidays = {
        2009: (
            (JAN, 1, market_closure),
            (JAN, 18, market_closure),
            (MAR, 12, market_closure),
            (JUL, 20, market_closure),
            (SEP, 20, market_closure),
            (SEP, 21, market_closure),
            (SEP, 22, market_closure),
            (SEP, 23, market_closure),
            (SEP, 24, market_closure),
            (NOV, 29, market_closure),
            (NOV, 30, market_closure),
            (DEC, 1, market_closure),
            (DEC, 2, market_closure),
            (DEC, 3, market_closure),
            (DEC, 17, market_closure),
        ),
        2010: (
            (SEP, 12, market_closure),
            (SEP, 13, market_closure),
            (SEP, 14, market_closure),
            (NOV, 15, market_closure),
            (NOV, 16, market_closure),
            (NOV, 17, market_closure),
            (NOV, 18, market_closure),
            (DEC, 7, market_closure),
            (DEC, 8, market_closure),
            (DEC, 9, market_closure),
            (DEC, 26, market_closure),
            (DEC, 27, market_closure),
            (DEC, 28, market_closure),
        ),
        2011: (
            (FEB, 17, market_closure),
            (JUN, 30, market_closure),
            (JUL, 21, market_closure),
            (AUG, 30, eid_al_fitr),
            (AUG, 31, eid_al_fitr),
            (SEP, 1, eid_al_fitr),
            (SEP, 4, eid_al_fitr),
            (NOV, 6, market_closure),
            (NOV, 7, market_closure),
            (NOV, 8, market_closure),
            (NOV, 9, market_closure),
            (NOV, 10, market_closure),
            (NOV, 27, market_closure),
            (NOV, 28, market_closure),
        ),
        2012: (
            (FEB, 5, market_closure),
            (JUN, 17, market_closure),
            (JUL, 23, market_closure),
            (AUG, 19, market_closure),
            (AUG, 20, market_closure),
            (AUG, 21, market_closure),
            (AUG, 22, market_closure),
            (OCT, 28, market_closure),
            (OCT, 29, market_closure),
            (OCT, 30, market_closure),
            (OCT, 31, market_closure),
            (NOV, 28, market_closure),
            (NOV, 29, market_closure),
        ),
        2019: (APR, 11, market_closure),
        2021: (
            (OCT, 3, market_closure),
            (OCT, 4, market_closure),
        ),
        2024: (FEB, 12, market_closure),
    }

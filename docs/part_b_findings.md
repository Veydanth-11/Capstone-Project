# Part B findings

**(a) Top states.**
Among the 12 states in the Tier-2 pool, Tamil Nadu has the highest mean growth (15.7766%) and the highest mean literacy (81.8444%), and Kerala has the highest mean internet use (46.9667%). No single state dominates. Tamil Nadu leads two of the three, but its growth lead over the next state, Odisha (13.3074%), is only 2.4692 points (15.7766 - 13.3074), and Kerala's literacy (81.6444%) is only 0.2000 points below Tamil Nadu's (81.8444 - 81.6444). Kerala leads on internet use by 13.8275 points over Tamil Nadu, the next state (46.9667 - 33.1392).

**(b) The pair above 0.70.**
Only one pair of indicators is above 0.70: internet_users_pct and per_capita_income_inr, with a correlation of 0.8077. My decision is that income gets no weight and internet use keeps its weight. Internet use measures digital reach, which is what a consumer brand needs, and income largely tells the same story. If both were weighted, the same underlying thing (how well-off and connected a district is) would be counted twice. It would have extra influence on the ranking, and growth and literacy would count for less.

**(c) Indicators that are close to independent.**
Growth is close to independent of the others: its correlation with literacy is 0.1664, with internet use -0.0237 and with income 0.0356. This makes growth useful as its own criterion, because it adds information that literacy, internet use and income do not already give. Literacy and internet use (0.4018) move together only moderately, so they still measure different things.

**(d) A lurking variable.**
A district's degree of urbanisation (how city-like it is) could raise both its literacy and its internet use without literacy causing internet use; the data shows correlation (0.4018), not causation, so the cause is unknown.

**(e) A limitation of district averages.**
A district average can hide who actually lives there: a district with a high average internet use may have most of its users in one town while the villages are offline, so the average may not describe the shoppers the brand would really reach.

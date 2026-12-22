tt_title = "China now makes 3x the solar power of the US. In 2015 they were level"
tt = """Solar power by country: China made 1,175 terawatt-hours of solar electricity in 2025, three times as much as the US.

Ten years ago the two were level. In 2015 China and the US each made about 39 terawatt-hours.

Since then China's solar output has grown about 30 times and the US's about 10 times, to 389. India is now third with 196, ahead of Japan (101) and Germany (90).

Germany and Japan were close behind them in 2015. Both have since been passed by India, which made just 7.1 back then.

Where do you think solar will be in another ten years?

Source: Our World in Data (Ember, Energy Institute), checked against China's National Energy Administration and the US EIA.

#solarpower #china #renewableenergy #energy #economics"""
ig = """Solar power by country: China made 1,175 terawatt-hours of solar electricity in 2025, three times as much as the US.

In 2015 the two were level, at about 39 each.

2025, terawatt-hours:
China 1,175 (about 30 times its 2015 output)
US 389 (about 10 times)
India 196
Japan 101
Germany 90

Germany and Japan were near the top ten years ago. India started at 7.1 and Brazil at 0.1.

Save this for the next time someone asks who leads on solar.

Source: Our World in Data (Ember, Energy Institute) · checked with China NEA and US EIA

#solarpower #renewableenergy #china #energy #dataviz"""
fb = """Solar power by country: China now makes three times as much solar electricity as the US

In 2025 China's solar panels produced 1,175 terawatt-hours of electricity. The US produced 389. Ten years earlier the two were level: in 2015 each made about 39 terawatt-hours.

That means China's solar output grew about 30 times in a decade, while the US's grew about 10 times. India is now the third biggest solar producer with 196 terawatt-hours, followed by Japan (101), Germany (90) and Brazil (89).

A terawatt-hour is a billion kilowatt-hours, the unit used to measure a country's yearly electricity output.

The 2015 list looked very different. Germany, Japan and Italy were all near the top; Brazil made almost no solar power at all (0.1 terawatt-hours) and now makes 89.

Every country in this top ten made more solar power in 2025 than in 2015. Italy, fifth in 2015 with 23, is now ninth with 45.

Which country do you think will be second in ten years' time?

Source: Our World in Data (Ember yearly electricity data, Energy Institute), checked against China's National Energy Administration and the US Energy Information Administration.

#SolarPower #Energy"""
alt = "Ribbon chart of the 10 biggest solar power producers, 2015 vs 2025, in terawatt-hours: China 39 to 1,175, US 39 to 389, India 7.1 to 196, Japan 35 to 101, Germany 38 to 90, Brazil 0.1 to 89, Spain 14 to 63, Australia 6.2 to 56, Italy 23 to 45, South Korea 4.2 to 38."
import json
for n,t in (("tt",tt),("ig",ig),("fb",fb)): print(n, len(t), t.count('#'))
print(len(tt_title))
json.dump(dict(tt_title=tt_title,tt=tt,ig=ig,fb=fb,alt=alt),open('/tmp/caps.json','w'))

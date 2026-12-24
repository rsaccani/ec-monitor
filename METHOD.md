# How electronic conspicuity is measured

**Version 1, in force from 4 October 2026, 00:00 UTC.** Every figure published
from that moment on follows the rules below. They were worked out and tested
on the live feed during 3 October 2026; the data of that day served to test
them and was discarded. Any later change to a rule is committed to this file
with its date and its reason, and the figures it affects say so. The
development history of version 1 was not published.

## 1. The data

The figure follows one packet through the rules of this section, in the order
the live measures apply them. It is a summary: the text below holds the full
rules, their dates and their exceptions, and it prevails where the two differ.
The nightly measures (section 10) add checks that need the whole day.

![Checks a packet passes before its airborne time is measured: feed window, timed position of an aircraft, owner's consent, ADS-B, possible speed and altitude, age of the fix, session length, possible distance, airborne speed. Each check names what happens to a packet that fails it.](img/packet-path.svg)

**Source.** The public APRS feed of the Open Glider Network (OGN), which
carries what its volunteer ground receivers hear by radio and what apps and
platforms forward to it over the internet.

**Area** (from 25 October 2026). The whole world. The service has always
read the feed of the whole world, so the live counts of sections 2 to 8
covered every position from the start, but until 25 October 2026 the ground
model ended at the edges of Europe (section 3), and outside them the height
above the ground was unknown. The raw recording (section 9) and the measures
computed from it each night (section 10) were limited to 35–72° N and
25° W–45° E: the recording until 21:17 UTC on 24 October 2026, the nightly
measures up to the day of 24 October. A figure whose window includes earlier
days counts, for those days, the European part only, and says so.

**Sources.** Each packet names its source in the APRS destination field (the
"tocall", listed in `tocalls.txt` in glidernet/ogn-aprs-protocol): FLARM,
ADS-L, FANET, OGN trackers, PilotAware, ADS-B, and each phone app or platform.
Position reports from the receivers themselves, delayed copies and synthetic
packets are left out. Some systems appear under more than one tocall, for
protocol versions or decoders: FLARM as OGFLR, OGNFLR, OGFLR6 and OGFLR7,
PilotAware as OGPAW and OGNPAW, and as the generic APRS when PilotAware's own
ground stations forward its devices (their prefix PAW identifies them; until
09:51 UTC on 5 October 2026 they were stored under other radio, and the
counts reassign those rows when they are computed, so the October 2026
figures include them). Each is treated as one source, so a device
heard under two of them is followed as one stream and counted once.
PilotAware's ground stations also rebroadcast the FLARM aircraft they hear,
under the PilotAware prefix with the FLARM device's address and the category
"ground support": in October 2026, 560 of the 1,463 PilotAware ids were such
copies. From 7 October 2026 they are not counted as PilotAware devices, and
the counts drop them whenever they are computed, so the October 2026 figures
exclude them too; the aircraft itself is counted under FLARM, its own system.
A genuine PilotAware ground vehicle, which declares the same category, is
lost with them, and is not an aircraft. Until
15:19 UTC on 4 October 2026 the systems of one address were followed apart, which split one
FLARM into two sparser streams that looked less visible than the device was
and counted its flying time twice; the October 2026 figures mix the two rules
up to that time.
FLARM's privacy mode gives the aircraft a random address (OGN prefix RND)
that changes about every ten seconds, so one aircraft in that mode shows up
as hundreds of addresses: 18,531 of them in October 2026 to the 10th, more
than the other FLARM addresses of the month, and 89% heard for under a
minute. ADS-B's random addresses rotate the same way. From 10 October 2026
these are left out of every device count, whenever the counts are computed,
and the month's number of them is given apart. On ADS-L and the trackers a
random address lasts like a fixed one, so it is a device and stays counted.

The nightly measures of section 10 link FLARM's random addresses back into
one aircraft, from 15 October 2026. The mode is FLARM's Enhanced-Privacy
Random Address (FTD-116, the FLARM FAMP Public Protocol, section 3.3): every
2 to 10 seconds the transmitter replaces its 32-bit address with
mix32(address XOR r), where r is a small random number sent in each packet
beside the address, so that an aircraft nearby can follow it. OGN forwards
only the lower 24 bits of the address and neither r nor the top byte, but
mix32 is linear over XOR, so the 256 possible top bytes and the four values
of r that FLARM's default allows give 1,024 candidates for the next address,
out of 16.8 million. A random address that starts within 30 seconds after
another ends is taken as its continuation when one of those candidates is
its address, the link is the only one leaving the first and the only one
reaching the second, and the two are the same system. Tested on two hours of
the recording of 10 and 11 October 2026: 522 and 722 links among pairs under
2 km apart, none among 2,159 and 2,933 pairs over 50 km apart, and 82% and
89% of the random addresses found their successor; the r found were spread
evenly over the four values. Over whole days, 3,151 random addresses made
1,133 chains on 10 October 2026 and 1,287 made 173 on 13 October, with no
link left out as ambiguous. From 16 October 2026 what is left unlinked is
tried again across one or two addresses never heard, which allows 4,096 and
16,384 candidates and 60 and 90 seconds; the same rule of a single link each
way applies. That made 949 chains of the 1,133 of 10 October, 423 of the 582
of 11 October and 150 of the 173 of 13 October, setting aside 43, 16 and 4
links as ambiguous; on 10 and 13 October no pair of addresses over 50 km
apart matched across two or three updates either.
Run both ways on 11 October, the longer links left the FLARM position
jumps and impossible streams exactly as they were, 47 and 1.
The link uses no position, so it holds for an
aircraft parked on the ground as for one flying, where the positions of a
standing aircraft give nothing to follow. A chain breaks when three
addresses in a row go unheard, or when a link is ambiguous, and the aircraft
then counts as two. The links serve
the aggregates only: the live map and the device check keep showing the
address as transmitted, since the owner chose that it should change, and no
chain is stored. The device counts above keep leaving random addresses out,
since a chain ends with every gap in reception and so cannot be followed
from one day to the next.

Three kinds of packet are left out because they describe no aircraft. FANET
forwards the reports of its weather stations and the beacons of its ground
stations under the same source as its aircraft. A position within 1 degree of
latitude and longitude of 0,0 comes from a device without a fix, or from a
FLARM packet decoded by a receiver that does not know where it is: FLARM sends
only the low part of the position and the receiver supplies the rest from its
own. Weather reports are left out from 08:20 UTC on 5 October 2026, the other
two from 08:51 UTC. Before that they were counted as FANET devices of unknown
category, and a weather station counted as flying whenever the wind it reported
reached 10 km/h. The October 2026 device counts were cleaned of them
afterwards.

Meshtastic, a mesh network for people on the ground that some receivers
decode, counts only for nodes whose id declares an aircraft type, from 10:22
UTC on 5 October 2026. Earlier rows of nodes that declare none are left out
whenever the counts are computed, so the October 2026 figures exclude them.

**Channel.** A packet is **radio** when it carries the reception figures that
a ground receiver adds (signal-to-noise in dB and frequency offset in kHz),
and **internet** otherwise. ADS-B is radio by definition, although its
receivers add no such figures. A source not yet listed is still assigned a
channel this way. The same device heard both ways is followed separately on
each channel.

**Privacy.** The OGN device database records each owner's choices, and the
OGN data usage terms require every service to respect them: a device whose
owner asked not to be tracked is dropped on arrival and appears nowhere, in
the map, the counts or the measures; one whose owner asked not to be
identified is shown and counted without its aircraft model or registration.
Devices are matched to the database by their 24-bit address. The nightly
run downloads the database each time and keeps the last good copy; when a
download fails it uses that copy and says so in its notes, and with no copy
at all it stops before writing anything, so an owner's choice is never lost
to a network error. How long a device address is kept is set out in section 9.

**Aircraft category** comes from the aircraft type in the packet's OGN id
when there is one, and from the APRS symbol otherwise (`g` paraglider or hang
glider, `'` glider, `^` powered aircraft, `X` helicopter, `O` balloon). Naviter writes a longer id of its own, with the aircraft type in other bits;
until 09:21 UTC on 5 October 2026 it was not read, and since Naviter sends the
glider symbol for every aircraft, its paragliders were counted as gliders in
the measures and without a category in the device counts.
The measures take the category of each packet. The device counts take one
category per device, source and month, and until 7 October 2026 it was the
one of the device's first packet of the month. FANET instruments switch to
ground tracking once the pilot has landed and then declare a static object,
so a pilot first heard after a landing was counted as one: 3,070 of the 9,096
October FANET rows up to that day were static objects. From 7 October 2026 a
later aircraft category replaces a stored ground support or static object
category, also on a row written earlier in the month once the device is
heard again; rows of devices not heard again keep the category they had.
From the same day ADS-B's category 0 is treated the same way. OGN's ADS-B
decoder sends 0 until the aircraft's emitter category has been received, so
it means "not yet known" there, and the first packet of most ADS-B aircraft
carries it: of the October 2026 ADS-B rows also in the raw recording, 1,654
were stored as 0 while most of the aircraft's packets declared a powered
aircraft, a helicopter or a paraglider.
Drone Remote ID, decoded by some OGN receivers and forwarded under its own
source, is counted as a radio system from 7 October 2026, and its devices as
drones whatever their id declares.
Remote ID can also reach OGN without any receiver on the ground: a phone
app picks it up and a server forwards it over the internet. The one such
path known, Drone Sky Check's AirSense, arrives under the ADS-B tocall
through the gateway IZ0QWM-10, as its developer described on 19 October
2026. From that evening those packets are counted as Remote ID, under
"net" since they carry no signal report, and so apart from the Remote ID
that receivers hear. Before then they would have counted as ADS-B
heard by radio; none appears in the raw recording of 12 to 19 October.
On 1 November 2026 Drone Sky Check moved to its own tocall, OGNDSC,
through the feeder DSCFEED; those packets are counted the same way, and
the old path is still recognised.

**Do not track.** A packet whose id carries the owner's no-tracking flag is
dropped on arrival, like a device marked in the OGN device database, from
09:21 UTC on 5 October 2026.

**Time** is the instant of the fix written in the packet. A packet whose fix
is more than 5 minutes older than its arrival is ignored, since it would open
a gap that never happened, and so is a packet older than the last one received
from the same device. A fix stamped more than 5 minutes after its arrival is
read as belonging to the previous day, and is therefore ignored as stale. An
app that regains coverage and sends its stored
positions in a burst therefore counts as invisible for the minutes it was
silent, which is intended: nobody could see the aircraft at the time.

**Airborne.** Two consecutive positions of a device on a channel form a
segment. A segment counts as airborne when the ground speed at both ends is
at least 8 kt (14.8 km/h; APRS carries whole knots) for paragliders and hang
gliders, 25 kt for gliders and 40 kt for powered aircraft; for any other kind, when it is at least 10 km/h
at either end. Until 11:00 UTC on 6 October 2026 the 10 km/h rule applied to every kind,
and the raw feed replayed under both rules showed what it cost: a powered
aircraft taxiing and a pilot packing up after landing were flying, and the
silence of a phone app on the ground counted as lost signal. Below 300 m
above the ground, apps on powered aircraft were without signal 33% of the
time under the old rule and 4% under the new one, while above 300 m the
figures barely moved. A paraglider soaring a ridge in a strong wind can fall
below 15 km/h over the ground and lose that stretch; a threshold of 10 km/h
at both ends kept most of the time on the ground and recovered little flight.
From 11:00 UTC to 17:45 UTC on 6 October 2026 the free-flight threshold
was written as 15 km/h in knots, which only 9 kt (16.7 km/h) passed. The
measures that count flying time (flying time itself, the distances of section
2 and 5, the disappearances of section 4) hold the time before 06:07:56 UTC
on 6 October 2026 under the 10 km/h rule: the raw feed was not recorded then
(section 9), so it cannot be computed again.

**FLARM's ground speed 0** (from 9 October 2026). Instruments that send
several protocols under one address send a ground speed of 0 on their FLARM
half while their FANET and ADS-L halves give the true speed: on 6 October
2026, 291 of 1,111 FLARM free-flight devices did so in most of their fast
segments, against none of 557 gliders and 1,095 powered aircraft. The
airborne rule takes the slower end of a segment, so every segment touching
such a fix failed, and flying time of free flight was short by 149 h, 8.3%
of the 1,797 h it should have had, on 6 October 2026 and 22.5 h (3.4%) on 7 October. On a FLARM fix of a
paraglider or hang glider a speed of 0 is therefore taken as missing, and
the speed that decides whether the segment is flown is computed from
positions: the distance to the same device's FLARM fix at least 5 and at
most 60 seconds earlier, divided by the time between them. The 5 seconds are
what keeps a parked instrument parked. Its position wanders by a few metres,
which over 5 seconds is under 1 m/s, while 15 km/h is 4 m/s; over the single
second between two FLARM fixes the same wander could read as flight. On
6 October 2026, of the 398 h of FLARM free-flight segments
ending at a 0, 1.2 h came out at 15 km/h or more within
30 m of the terrain model with the address's other systems silent or on the
ground, which is the most a pilot walking, a car or a wandering fix can have
added. The reported speed still serves wherever a speed is projected forward
(the estimators of section 2 and the predictions of section 6), since a speed
over 5 seconds of a circle is the chord and reads short. Other systems and
kinds keep the reported speed, because none of them showed the pattern.

**New session.** A segment longer than 20 minutes is treated as a new session
(the device was switched off, or the pilot drove to another site) by the
measures of sections 2, 3 and 5. Section 4 counts it as a disappearance.

**When the feed is cut** (from 24 October 2026). The service reconnects to the
feed whenever the server ends the connection or nothing arrives for 300
seconds, and the packets sent meanwhile are lost to it. Each reconnect is a
feed break, marked in the recording (section 9) so that the nightly measures
see it at the same instant. A feed break ends every open track of every
aircraft, as an implausible fix ends one aircraft's, and the next fix of each
aircraft starts a new one: no silence, time without signal, disappearance,
reception pattern or prediction spans it, and a device check (section 10.4)
records no interval or gap across it. A ground station's silence is counted up
to the break. The flights, circling runs, tows, parked runs and drone sessions
of section 10 run on through a reconnect, since the aircraft flew on while the
service was not listening, and ending them there would split one flight into
two.

Windows in which the feed is known bad are listed in
`data/feed-exclusions.txt` with their reason. Every packet arriving inside a
window is ignored by the live measures and by the nightly ones, and each edge
of a window is a feed break that also ends the flights and runs of section 10,
without inferring a landing. A ground station's silence inside a window is not
counted. The first window is 05:30 to 08:20 UTC on 24 October 2026, when the
service read the feed too slowly and the server dropped the connection 137
times; most of the packets of those hours were lost or arrived minutes late,
and the old rules counted the loss as aircraft out of reception. The totals
already stored for that day are corrected by replaying the recording under
both rules (`tools/ec_backfill_20261024.py`), except the per-day counts of
packets, segments and sessions, which are append-only and keep the window.

**Implausible segment.** A segment implying more than 500 km/h is excluded:
some addresses are shared by several devices at once, and followed as one
device they produce jumps of hundreds of kilometres. From 11:00 UTC on
6 October 2026 a
position of a paraglider faster than 100 km/h, of a hang glider faster than
150 km/h, or of either above 6,000 m is excluded too: the feed carried a
"paraglider" at 8,150 m and 157 km/h, most likely a sounding balloon with a
tracker set to that category, and another reporting 702 km/h.

**Impossible tracks** (from 9 October 2026). Every kind of aircraft now has
limits of its own, a ground speed and an altitude above sea level that no
aircraft of the declared category reaches even with a strong tailwind:
paraglider 100 km/h and 6,000 m, hang glider 150 km/h and 6,000 m (both as
above), glider 400 km/h and 15,000 m, tow plane, powered aircraft and drop
plane 800 km/h and 15,000 m, helicopter 400 km/h and 8,000 m, skydiver
400 km/h and 10,000 m, airship 200 km/h and 10,000 m, drone 350 km/h and
10,000 m, jet 1,300 km/h and 20,000 m, balloon 400 km/h and 40,000 m, any
other 1,300 km/h and 40,000 m. A fix beyond its category's speed or altitude
is excluded like an implausible one, and a segment longer than 2 km that
implies more than the category's speed is excluded like an implausible
segment; under 2 km the 500 km/h rule alone applies, since a short step
between the fixes of two systems with slightly different clocks can look fast
without the aircraft having gone that far. Where a category's limit is above
500 km/h, the segment rule uses the limit instead: until 9 October 2026 a jet
or a fast turboprop sending FLARM lost every segment flown above 500 km/h. The raw recording of 6 October 2026 showed the need:
97 of 2,665 powered streams, 26 glider, 20 free-flight, 16 helicopter and 6
drone streams had impossible tracks, among them altitudes of 64.5 to
65.5 km, which is 2¹⁶ m, a small negative altitude in an unsigned 16-bit
field, and drones whose "flights" reached 65 km above the ground and
980 km/h. The limits are physical ones on purpose. A threshold drawn from
how a kind usually flies, such as the 350 km/h and 300 km of extent first
used for drones, would cut honest flying: a powered aircraft covers 300 km
in a day, and a turboprop declared as a powered aircraft cruises at
550 km/h. The nightly measures (section 10) also set aside a whole stream,
one address on one system, for its day when at least half of its fixes (and
at least 20) are impossible, by an altitude beyond the limits or by an
impossible segment from the stream's previous fix: such a stream is an
address shared by two devices
far apart, or a device sending garbage, and its possible fixes are as likely
to belong to the wrong aircraft as to the right one. A stream with fewer
impossible fixes keeps the rest as honest flying. A reported speed beyond the
limit drops its fix and takes no part in this verdict, because a speed field
in the wrong unit leaves the positions right. SafeSky devices sending km/h
in the knots field are the known case: with the reported speed in the
verdict, 7 SafeSky streams were set aside whole on 6 October 2026. What each step removed on
6 and 7 October 2026: the fixes beyond the limits cut 2.3 and 0.7 h of drone flight (6.7% and 3.3% of it), 0.4 and 0.3 h of gliders, 0.3 and 0.04 h of helicopters, 0.2 and 0.5 h of powered aircraft; the segments beyond the limits cut another 0.2 and 0.02 h of gliders, 0.3 and 0.25 h of helicopters and 0.07 h of free flight; jets gained 10 and 8 h that the 500 km/h rule had cut. Two streams were set aside on 6 October and none on 7 October, and the flying time they would have kept was under 0.1 h, so the whole-day verdict changes almost nothing on these days and is there for the day a shared address flies. All of it is counted on the
data-quality page (10.4).

**Garbage position streams** (nightly measures, from 26 October 2026). One
radio sending nonsense, or one station decoding a device wrongly, produces
positions that belong to no aircraft, while the same address heard by other
stations is real: on 23 October 2026 the station LSMD garbled about forty
Swiss aircraft that 17 to 35 other stations heard right. The unit judged is
therefore one address at one receiving station over the UTC day, and only
that pair's fixes are dropped. A pair is judged from 20 fixes (the same fix
heard twice in a row counts once), and is garbage on either of two counts:

- **Jumps.** Two consecutive fixes at most 10 seconds apart and more than
  5 km apart are a jump. With at least 20 such pairs of fixes, at least 10
  jumps and jumps in over 5% of them, the fixes are chained greedily into
  tracks (a fix joins an open track it could reach at 350 m/s plus 0.5 km).
  An address shared by two real aircraft chains into a few tracks, 0.01 to
  0.2 new tracks per jump, while garbage opens 0.6 to 1.4; above 0.5 the pair
  is garbage.
- **Altitude or climb that lie.** An altitude above 20,000 m or below
  -500 m on 3% of the fixes or more, or a vertical speed pinned at the
  instrument's full scale (9,900 to 10,100 ft/min) on 10% of at least 50
  fixes that carry one. This count needs a second opinion: it applies when
  no other station heard the address that day, or when the other stations
  contradict the pair more often than they confirm it. A fix is confirmed
  when another station has a fix of the address within 5 seconds and 2 km of
  it, and contradicted when none is within 2 km and one is over 5 km away.

An address flagged at every station that heard it is garbage at its source,
and its fixes go everywhere (FLRDD0C75 on 18 and 24 October 2026, at 5 to 7
stations). A station gets a maintenance note (10.5) only for addresses that
another station heard cleanly and that its own fixes contradicted more often
than they agreed: F9C918 at LKSU and LKOL on 24 October 2026, 106 and 65
fixes confirmed against 7 and 1 contradicted, is more likely two aircraft on
one address than a station at fault. ADS-B is not judged. From 3 to 5
November 2026 the rule judged 14,000 to 15,000 pairs a day and flagged 25,
14 and 10.

**Station clock fault** (nightly measures, from 26 October 2026). A station
whose clock is wrong stamps packets minutes away from when they arrive, and
the 5-minute rule for stale and future fixes drops them: edle3 on 24 October
2026, from 14:38 to 15:43 UTC, reported an NTP offset of 16,000 ms (not
synchronised) and lost 43.6% of its fixes in its worst hour. A UTC hour with
at least 100 fixes from a station, more than 30% of them dropped this way,
is listed as a clock fault and opens a note on the station's card. On
18 October 2026 that threshold marked 2 station-hours of 7,609; from 3 to 5
November 2026 it marked 11 to 32 station-hours at 9 to 11 stations a day.
The dropped fixes were never measured, so the rule changes no figure; it
tells the operator why the station's traffic thinned.

**ADS-B** is counted among the sources but left out of the measures of
visibility and of flying time, being almost entirely airliners.

**Flying time** of each kind of aircraft is measured once per aircraft. Every
fix of the same 24-bit address joins one timeline, whichever source and
channel it came by except ADS-B, and the airborne segments of that timeline are added up
with the rules above. A paraglider whose instrument sends FLARM, FANET and
ADS-L under one address counts its time once, and so does a pilot whose phone
app uses the address of the aircraft's own device. Two devices with different
addresses on one aircraft still count twice, and an aircraft nobody hears
counts nothing. The measure starts at 15:19 UTC on 4 October 2026, and for
aircraft of unknown category at 08:33 UTC on 5 October 2026, when the time the
FANET weather stations had added to that category was removed.

**Systems per aircraft.** One aircraft is one 24-bit address, and its
systems are the sources it was heard by in the month, on either channel:
FANET by radio and through an internet gateway is one system. Systems are
grouped as radio, phone app or tracker, and platforms that only relay other
sources are left out, as are aircraft heard by ADS-B alone, almost all
airliners (until 17:45 UTC on 6 October 2026 they were counted, and
10,820 of them sat among the powered aircraft of October). An instrument that sends several protocols under one
address therefore counts as one aircraft on several systems, and so does a
phone app set up with the address of the radio device on board, which SafeSky
asks its users to do. Two devices with different addresses on one aircraft
count as two aircraft. Combinations shared by fewer than 5 aircraft are
pooled. These counts need the device addresses, so they exist for the months
whose addresses are still kept (section 9).

## 2. Visibility through the network

The question: for how much of its flight does somebody watching through a
network see an aircraft more than a given distance from where it really is?
Watching through a network means through ground receivers or the internet,
which is how U-space services, drones, rescue teams and tracking maps see
aircraft. Between two aircraft close to each other, two radios hear each
other directly even where no ground receiver does, and a phone does not;
that case is outside what this feed can show.

**Distance between positions.** A gap is judged by how far the aircraft
moved. Thirty silent seconds leave a paraglider 300 m from its last point and
a glider at 150 km/h more than a kilometre and a quarter. The thresholds are
**300 m**, the distance by which a device that sends a position every 150 m
falls behind when one transmission is lost, and roughly where a paraglider
becomes hard to find by eye, and **1 km** and
**3 km**, for the tail and for fast aircraft, which cover 300 m in a few
seconds.

**Three levels.** The position shown is **up to date** while it is within
300 m of the aircraft, **approximate** between 300 m and 1 km, which still
tells anyone watching that an aircraft is about there, and **lost** beyond
1 km: more than a minute and a half of silence for a paraglider at 36 km/h,
15 seconds for an aircraft at 240 km/h. The page leads with the share of
time lost and gives the share up to date beside it.

**Estimate.** The published figures use the **last point**: the position a
plain map shows, where the last packet put the aircraft. It is the same
yardstick for every source, and it depends only on how far the aircraft moved
before its next packet arrived. Two more estimates are kept in the data: one
moving the aircraft on along its last course at its last speed, or holding it
in place when that packet reported circling; and the same with the turn rate
ignored. The value of course, speed and turn rate is measured properly in
section 6.

**Measure.** For a segment of T seconds, the error E is the distance between
the estimate at the end of the segment and the position the next packet
reports. Within the segment the error is taken to grow linearly from zero to
E, so the time beyond a threshold D is T × (1 − D/E) when E exceeds D. The
figure is **the share of airborne time during which the position shown was
more than D away**, summed over the segments of a group (source, channel,
aircraft category, height band, cell). For an aircraft circling in a thermal
the true error oscillates rather than grows, so this overstates the gap a
little; the choice is deliberately the cautious one.

The figure shows one segment of a glider at 120 km/h whose next packet arrives
after 60 seconds.

![The error grows in a straight line from 0 to 2 km over 60 seconds: the position is up to date for 9 s, approximate for 21 s and lost for 30 s.](img/segment-error.svg)

**Time without signal, for comparing channels (from 5 October 2026).** The
distance measure above mixes three things: the coverage of the channel, how
often each source chooses to send, and the speed of the aircraft. Some apps
send a position once a minute by design, and in that minute a glider covers
two kilometres whatever the network does. How far behind an aircraft falls
therefore depends on how often each app chooses to send, which is a property
of the app. Speed weighs in the same way: 1 km is a minute and a half of
silence for a paraglider at 36 km/h and 15 seconds for an aircraft at
240 km/h, and gliders and powered aircraft fly faster high above the ground
than in the circuit, so a distance threshold also changes with height.

To compare the channels themselves, the comparison between radio and phone
apps (question 2 of the page), the losses by height above the ground
(section 3, question 3) and the map of where aircraft are lost (question 6)
count only the **time without signal**: for each segment of T seconds, the
part beyond the interval the source keeps by design at the slower end's
speed, plus a tolerance of 10 seconds, the same rule as section 8. How often
a source should send is a separate question, answered by the measure in
seconds and metres of section 5 (question 4 of the page).

The intervals kept by design are those of section 8 for the apps, and for
radio: **FLARM and ADS-L 1 second**, **OGN trackers and PilotAware
2 seconds**, **FANET 15 seconds**. FANET's specification sets its interval
by the number of FANET devices in range, floor((neighbours / 10 + 1) × 5 s):
5 seconds with fewer than ten, 10 with ten to nineteen, 15 with twenty to
twenty-nine, so that a busy site does not saturate the channel. On
6 October 2026 the feed showed it: with fewer than ten FANET devices within
10 km the commonest interval in flight was 5 seconds, with ten to nineteen
the median was 17. Counting from the network the devices a FANET instrument
hears would undercount them, since the network does not hear every device,
so the method takes 15 seconds, the interval up to 29 neighbours. For an
isolated pilot it is lenient by up to 10 seconds a silence. Until 11:00 UTC
on 6 October 2026 FANET was judged by 5 seconds, which counted its slowing down
at busy sites as lost signal. With the 10-second tolerance, a radio counts as
without signal after a silence of 11 to 25 seconds. Sources whose interval is not
known, radio or app, are left out of this measure; ADS-B stays out as
everywhere else. So are the packets of a radio system forwarded by an
internet gateway (FANET base stations, for one): this measure judges
reception by the radio network, and their timing is the gateway's. On
6 October 2026, between 09:00 and 13:00 UTC, they were 132 hours of free
flight on FANET.

The radio channel is followed per aircraft: all the radio packets of one
address, whatever system carries them, form one timeline, and a silence
counts beyond the longest interval among the systems heard from that address
in the previous 20 minutes, so only when every system is late on its own
interval: the per-system rule, applied to the aircraft. Until 17:45 UTC on
6 October 2026 the shortest was used, which judged an instrument's FANET
packets by FLARM's 1 second and counted FANET's designed interval as silence
again. Many
free-flight instruments alternate FLARM, FANET and ADS-L under one address,
and summed system by system such an aircraft would weigh two or three times.
On 6 October 2026, between 09:00 and 13:00 UTC, free flight by radio was
without signal 47% of the time system by system and 37% per aircraft: 32%
for aircraft sending two or more radio systems, 54% for those sending one,
almost all FANET alone. Four fifths of that time were silences of one to twenty
minutes, at every height. The figures per system stay in the data, and are
what each system achieves alone. Two devices of one pilot
under different addresses are still two aircraft. This applies from 13:17
UTC on 6 October 2026, the hours from 06:07:56 computed from the raw
recording.

The rule applies from 17:51 UTC on 5 October 2026, and the
airborne rule and FANET's interval changed at 11:00 UTC on 6 October 2026.
The figures for these questions count only the time judged under the current
rules, from 06:07:56 UTC on 6 October, when the raw feed began to be recorded
(section 9). The hours up to 12:16 UTC that day (13:17 for radio followed
per aircraft) were computed from the recording, for positions in Europe, the only ones recorded; from then the
service counts them itself. The time judged under the earlier rules, from
17:51 UTC on 5 October, stays in the database and is not used.
The distance measure stays in the data and on the page for each source,
where it describes what a map shows, cadence included.

## 3. Where and how high

Every segment is attributed to the place and height where the aircraft was
last seen before it, which is where coverage gave way:

- **Height above sea level**, in bands of 1,000 m, up to "above 4,000 m".
- **Height above the ground**, in bands of 0–300, 300–600, 600–1,200,
  1,200–2,000 and above 2,000 m. Mobile coverage is expected to weaken with
  height above the ground, because cell antennas are tilted downwards, and in
  the mountains that height and the altitude differ by thousands of metres.
  The boundaries follow the claims the data should test: mobile operators
  describe coverage as reliable up to 300 m and patchy up to about 1,000 m,
  and the 2021 feasibility study for EASA, a desk study by Horváth &
  Partners with no flights of its own, quoted trials by others (SafeSky's
  among them) that lost the tracking link between 600 and 1,200 m above the
  ground. Corrected on 8 October 2026: until then this section read as if
  the study had recorded the loss itself. The ground is the
  NOAA ETOPO 2022 surface model at 15 arc-seconds (cells of about 460 by 310 m
  at the latitude of the Alps), over 35–72°N and 25°W–45°E until 24 October
  2026 and from 60°S to 90°N at every longitude from 25 October, with the
  same cells over Europe; over the sea it is
  the sea surface. The ground under an aircraft is interpolated between the
  centres of the four nearest cells (bilinear), which follows a slope across
  a cell; the value of the one cell containing the point would treat the
  slope as flat. Tested on the Alps by averaging the model to cells twice as
  large and reading it back at 400,000 random points, interpolation lowered
  the error on the steepest tenth of the ground from a median of 100 m to
  30 m, and its 90th percentile from 220 m to 90 m. Relief smaller than a
  cell stays: close to a ridge the ground can still differ from the model by
  some tens of metres to over a hundred, which moves segments near a band
  boundary without changing a band's result. Outside that area the height
  above the ground is unknown.
  The interpolated surface is also a few metres too high on many airfields
  and valley floors, so an aircraft standing on the ground can come out 1 to
  8 m below it. Such heights are kept as they are, since they show where the
  model is too high, and fall in the lowest band. The nightly log counts the
  heights below the model by how far below they were: on 14 November 2026
  about 740,000 lookups, more than half by less than 5 m and 4% by 50 m or
  more, which is beyond any error of the model near an airfield and most
  likely an altitude wrong at the source.
- **Cell**, a square of 0.25 degrees (about 28 by 19 km in the Alps), for a
  map of where each channel loses aircraft.

## 4. Disappearances

The share of time of section 2 counts only segments that close, and its
denominator is the time aircraft were seen. An aircraft lost for good, or for
longer than a session, adds nothing to it. So every disappearance is counted
as well.

A device last seen airborne that falls silent counts one disappearance for
each threshold its silence exceeds, **2, 5 and 20 minutes**, at the height
above sea and above the ground of its last position: when it is heard again,
for the thresholds the gap exceeded; when it has been silent for 20 minutes
without being heard again, for all three. A paraglider silent for 2 minutes
has moved more than a kilometre at 36 km/h. Divided by the airborne hours at
the same height, this gives **disappearances per hour flown**. Near the ground
the figure includes landings; high above it nobody lands and nobody switches
an instrument off, so a disappearance there is almost always lost coverage,
and bands and channels can be compared without knowing how many aircraft were
up there unseen.

## 5. How often packets arrive, and seconds against metres

Every airborne segment is counted by its length, at most 2, 4, 8, 16, 32 and
64 seconds, by source, channel, category and height band: the real interval
between received packets.

The update rule this project argues for is a distance: a position is sent
whenever the aircraft has moved a set number of metres from the last one,
with a slow heartbeat for an aircraft that is not moving. Light aircraft such
as paragliders and hang gliders carry small batteries, often a phone's, and a
rule in metres spends transmissions only when the position has changed; and
the airspace is shared by aircraft whose speeds differ tenfold, so a fixed
interval leaves a fast aircraft far from its last point and makes a slow one
transmit for nothing.

Requirements discussed for U-space are stated in seconds (an update within 3
to 6 seconds with 95% probability). To show on the same flights where the two
readings disagree, the share of airborne time during which the last position
was no older than 3, 6, 15 and 30 seconds (min(T, X) of each segment) is kept
beside the distance measure. A paraglider at 30 km/h sending every 150 m
updates every 18 seconds and fails a 6-second requirement while its position
is never more than 150 m off; an aircraft at 250 km/h updating every 6
seconds passes it, after moving 400 m.

How far each kind of aircraft moves in a given silence is read from the
measures of section 6: the error of the fourth prediction, S itself, 10
seconds ahead in straight flight is the distance flown in those 10 seconds. Its
median per kind, and the seconds after which the position falls 300 m
behind (10 × 300 / that median), are shown with question 4.

## 6. The turn rate

**Where it comes from.** It is sent by the aircraft in FLARM's current
protocol, by the OGN tracker (from its own GPS headings), by FANET devices
that include the optional byte, and by VarioVoice. ADS-L has no such field: a
few receivers derive one from the previous packet, so the same packet appears
with a turn rate through one station and without it through another. FLARM's
old protocol, ADS-B, PilotAware and the generic APRS stream write zero or
nothing; Naviter does not document it. A turn rate is therefore used only
from the sources that send it, and for each device only from its first
non-zero value, since a device that only ever reports zero is not sending
one. It is read as half-turns per minute, positive to the right; on the live
feed the reported rate agreed in sign with the observed change of course 97%
of the time, at 2.95 degrees a second per unit against the 3 expected.

**Predicting a few seconds ahead.** The turn rate matters at the horizon of
collision avoidance, 5 to 20 seconds and tens of metres. For received
positions P (at most one every 3 seconds per device, to keep the cost on the
server low) and horizons of 5, 10 and 20 seconds, the earlier position S
closest to that horizon (within one second) is the start, if it reports a
course and at least 10 km/h. Four predictions of where the aircraft will be
at the time of P are scored by their distance from P:

- a straight line along S's course at S's speed;
- an arc with the turn rate a receiver derives from S and the position 2 to 6
  seconds before it;
- an arc with the turn rate S carries;
- S itself.

Results are kept by source, category, horizon, and circling (a turn rate of
at least 2 half-turns per minute, a full circle a minute) or straight flight,
as counts in error bins (5, 10, 15, 20, 30, 40, 50, 75, 100, 150, 200, 300,
500 m and over) with the sum of the errors, so that medians and means can be
read. The derived and the sent turn rate are compared only at the instants
where both exist. A prediction implying more than 500 km/h is excluded.

**When packets are lost.** A turn rate in the packet matters most when
packets are lost, as when a pilot's body shields the radio: the receiver then
holds two positions far apart in time. Over 8 seconds a paraglider in a
thermal turns a third of a circle, over 16 more than half, and past half a
circle the two courses alone point the wrong way: 240 degrees to the right
read as 120 to the left. The loss is emulated on the same tracks: for gaps of
2, 4, 8, 16 and 32 seconds, the receiver is assumed to have kept only the
start S and the position that long before it (within half a second), and
these predictions are scored at the same instants:

- an arc with the turn rate derived from the two courses, the shorter way
  round (`derived_g*`);
- an arc with the turn rate derived from the two courses and the two
  positions (`derived_pos_g*`, from 24 December 2026);
- an arc with the turn rate S carries (`transmitted_g*`);
- the straight line, as a reference (`straight_g*`, from 17 October 2026;
  before that it was scored on every circling fix, a larger and different
  sample).

A gap of 32 seconds is about the interval at which a phone app sends.

**The turn from courses and positions** (from 24 December 2026). The change
of course between the two fixes gives the turn up to whole circles. Of the
turns that fit it, up to 30 degrees a second (a circle in 12 seconds), the
receiver takes the one whose arc, flown backwards from S at S's speed, ends
nearest to the earlier position. Where no turn is slow enough, it keeps the
shorter way. Wind moves the earlier position off that arc, and the more so the
longer the gap, so the choice can still be wrong.

The reason for the addition: until that date the lossy case was judged by the
courses alone, although every packet carries the position too. Real receivers
do work that way: of two open-source firmwares read on 24 December 2026, one
derives the turn of an ADS-L target from the two courses, the shorter way
round, and the other predicts a straight line once packets are more than 3
seconds apart. The two derivations answer different questions. Against
`derived_g*`, the sent turn rate shows what it gives to a receiver that looks
at the courses alone; against `derived_pos_g*`, what it gives beyond what a
receiver could work out by using the positions too. The figures published before that
date for a 16-second gap made only the first comparison, and so overstated the
second. The answer is now given as a range: without the turn rate, from the error
of courses and positions to that of the straight line; with it, one figure.

None of the three ways of doing without a turn rate is best in every
situation. Courses and positions win while circling; the simpler ones suit an
aircraft that is not circling, which is most of the time. There, 10 seconds
ahead after a 32-second gap, the mean error in November 2026 was 54 m from the courses alone, 64 m from courses and positions
and 49 m for the straight line, with medians of 29, 29 and 23 m. The method
with positions does worse on average because it sometimes picks a full circle
that was never flown: after 32 seconds a slow enough circle fits the courses
as well as a straight flight does, and a change of speed or wind can make it
fit the positions better. Up to 8 seconds the two derivations nearly agree. The
published comparison is about circling aircraft, where they differ most.

`derived_pos_g*` was also computed back over the raw recordings, from 6 October
2026; the hours missing from the recordings (part of 19 October) are missing
from it too. A replay of November gives the circling figures published live to
within 0.01%. Outside circling it holds 5% fewer predictions, because it forgets
every midnight which aircraft have already sent a turn rate, and so leaves out
their straight flight before the first turn of the day; the mean errors of the
other methods move by less than 1 m.

The figure is a worked example of the geometry, with no measured data.

![Three steps. An aircraft turns right by 240 degrees in 16 seconds while its packets are lost. Two turns fit the headings of the two packets, 240 degrees to the right and 120 to the left; flown backwards from the second packet, only the right turn leads to the first. A receiver using the headings alone guesses left and is 139 m off ten seconds later.](img/turn-prediction.svg)

## 7. How an installation shields the signal

An aircraft circling in a thermal turns through a full circle every 20 to 30
seconds, so its transmitter faces a ground receiver from every side in turn,
equally often. If the installation radiated equally well all round, the
packets received would be spread evenly over the angle between the
aircraft's heading and the direction of the receiver; where a body or an
airframe shields the antenna, they go missing.

![Left: an aircraft seen from above at four points of one turn, showing the station its nose, left wing, tail and right wing. Right: the twelve sectors of 30 degrees around the aircraft, the first centred on the nose, with an invented shadow in the three sectors around the tail.](img/shielding.svg)

For every radio packet received while circling from an aircraft in flight
(at the ground speed of the airborne rule for its kind, from 17:45 UTC on
6 October 2026, since an aircraft turning while it taxis is not circling; a
turn rate of at least 2
half-turns per minute or, without one, a change of course of at least 6
degrees a second since the previous packet, no more than 10 seconds earlier),
the angle is recorded in twelve sectors of 30 degrees, by source, category
and distance to the receiving station (0–5, 5–10, 10–20, 20–40, over 40 km),
whose position comes from its own reports in the feed. The sectors are centred
on the heading, the first from 15 degrees left of it to 15 degrees right, so
the nose, the wings and the tail each fall in the middle of one. Until
6 October 2026 the sectors began at the heading, the first from 0 to 30
degrees; those counts are kept apart and never added to the new ones, and the
page draws them, each at the centre of its sector, only until the new ones
are enough for a chart. The receiver's
signal-to-noise ratio, corrected for distance by the free-space loss (adding
20·log10 of the distance in kilometres), is summed per sector, so the shadow
can be read in decibels. While an aircraft circles, every receiver sees it
from every side equally often, so differences in receiver sensitivity cancel.

Stations close to the aircraft receive almost every packet whatever the
direction, which hides a shadow; it shows at the far stations, where the
signal is near the limit of reception. The packet pattern is therefore drawn
from stations more than 20 km away. The signal-to-noise ratio is read from
stations within 5 km: there few packets go missing, so the average is not
raised by the weak ones dropping out, as it is farther away. The two are
independent readings of the same shadow, from different stations and
different quantities.

What the shadow costs in range is derived from the second. The difference in
decibels between the strongest and the weakest sector becomes a share of the
range, 10^(−dB/20), on the assumption of two aircraft in line of sight,
where the signal falls with the square of the distance: every 6 dB halves
the range. Each sector needs at least 300 packets with a signal-to-noise
ratio before the figure is given.

The receiving stations are on the ground, below the aircraft, so both
readings concern the signal that leaves the transmitter downwards: a station
5 km away and 1,000 to 2,000 m lower is seen 10 to 20 degrees below the
horizon, one 20 to 40 km away 2 to 6 degrees below. While circling the
aircraft is also banked, by 20 to 45 degrees, so a station on the inside of
the turn lies well below the pilot's horizontal plane and one on the outside
above it. Towards another aircraft at the same height the shadow may be
stronger or weaker; no ground station can measure it.

Gliders and powered aircraft on the same radio system are the comparison,
and an imperfect one. FLARM's antenna note answers "Does the human body
attenuate the FLARM signal?" with "Yes", and the most common glider
installation sits on or above the instrument panel with the pilot right
behind it, while carbon-fibre fuselages shield further. In powered aircraft
the antenna may be on the panel, on the canopy or under a metal fuselage,
and circling is mostly the turns of a circuit, a smaller sample. The
comparison is between ways of carrying a transmitter: on a paraglider
pilot's harness or pod, mostly in front of a glider pilot, and in a powered
aircraft. The feed shows one receiving station per packet, the first to
forward it, and a phone app has no receiving station, so this measure
applies to radio only.

## 8. How much flying happens where phone apps work

Whether an app-based means of compliance is viable depends on where people
fly, above all where carriage cannot be enforced. For each month:

- A cell counts as **covered by apps** when phone apps logged at least 2 hours
  of airborne time in it and had signal for at least 95% of that time. Each
  app sends at its own pace, and each is allowed an interval: SafeSky 2
  seconds, Naviter 60, and VarioVoice once the aircraft has moved 150 m, but
  never sooner than 10 seconds nor later than 45. Measured on the feed in
  flight on 6-9 October 2026, SafeSky's positions reach OGN every second
  (for 92% of 1,356 devices), except some SafeSky-assigned ids in free flight
  in France and Switzerland, at 6-10 seconds; Naviter's every 60 to 62. The
  2 seconds are slightly lenient and the 60 strict by a second or two, both
  well inside the 10 seconds added below. For each interval between
  two fixes, only the part beyond the interval the app is expected to keep at
  the slower of the two speeds, plus 10 seconds, counts as time without
  signal. An app whose cadence is not known is left out of the judgement.
  This rule applies from 16:04 UTC on 5 October 2026. The figure counts the
  apps' time and the free-flight time (below) from 06:07:56 UTC on
  6 October 2026 under the rules of section 2, the hours before 12:16 UTC
  computed from the raw recording. Until 16:04 UTC on 5 October a cell was judged by
  whether the apps' last position stayed within 300 m of the true one, which
  mostly measured where Naviter is used, since a fix a minute leaves an
  aircraft behind on the map whatever the coverage.
- The airborne time of paragliders and hang gliders is counted per aircraft,
  whatever systems carry it and radio included, so that pilots who carry no
  app count too, and attributed to the cell where each segment began. From
  11:00 UTC on 6 October 2026 a pilot heard on two systems counts once; until then the
  time was summed over every source and channel, which counted such pilots
  twice and gave them twice the weight, and those figures are no longer used.
- The figure is the share of that time spent in covered cells, among the
  cells with at least 2 hours of app data. Counting the other cells as not
  covered gives a lower bound over all the time, published alongside. Both
  are published only when less than half of the time falls in cells with too
  little app data. Two devices of one pilot under different addresses still
  count twice, which a spot check on 5 October 2026 found rare.

## 9. What is kept

Monthly lists of device addresses per source and channel, for counting
devices; daily and monthly totals per source, channel, category, height band
and cell for the measures above; reception counts by angle; prediction errors
by bin; the daily totals of section 10 and of PATTERNS.md, and for each
aircraft that circled,
its thermals to each side per day. Apart from the raw feed kept for 30
days, described below, no track is stored, and the only positions kept are
the last one of each device, for 24 hours, so that the device check can
answer. The only per-device figures kept beyond 24 hours are the 30-day
reception counts described below.

The device check (conspicuity.eu/check/) answers for one address, or for a
registration or competition number that the OGN device database shows as
identified and that belongs to a single device: per system, the last fix of
the past 24 hours with its receiver, the packets heard, the declared
category, the interval between positions, the signal against other devices
of the same system at the same distance, and the silences longer than a
minute. It never returns a series of positions. A name shared by several
devices gets the list of those devices to choose from, and no position.
Devices whose owners asked not to be tracked are answered as such, and
random addresses are not kept.

From 25 October 2026 the device check also shows how the signal varies around
the aircraft, per system. Each airborne reception by a station farther than
20 km (closer ones hear every side and hide a shadow, section 7) is filed by
the side of the aircraft the station sees, in 12 sectors of 30 degrees centred
on the nose, with the signal scaled to 10 km by the slope of section 10.5; at
most the 360 newest receptions of the last 24 hours are kept per system. Each
sector shows its median against the system's own median, only once 8 sectors
hold 10 receptions each, and beside it the usual pattern of the same source
and category from the circling receptions of section 7 at 20 km and beyond.
The two differ in what they take in (every airborne reception against circling
ones only) and in the distance correction (the fitted slope against free
space), which matters little for a pattern read against its own median.

The same pattern over 30 days follows (from 25 October 2026), beside the 24-hour
one and only for a device heard in the last 24 hours. The nightly batch
(section 10) files, per UTC day, address, source and sector, the number of far
airborne receptions and the sum of their signal scaled to 10 km, with the
selection of the live pattern: radio receptions from a station farther than
20 km, at the airborne speed of the packet's own category, the first copy of
each fix. No position, time or station is kept, and the rows older than 30 days
are deleted by the same run. The check sums the days and shows each sector's
mean signal against the mean of all the system's receptions, with the same
rule of 10 receptions in each of 8 sectors. It is a mean, since a table of
sums cannot give a median; the live 24-hour pattern uses medians, so a few
very weak receptions move a 30-day sector more than a 24-hour one. The page
says how many of the 30 days have receptions. A day not yet computed, a
reception that arrives before its station has beaconed its position, and a
device that sends under a random address are absent from it.

A device address can be traced to an aircraft and its pilot, so the lists of
addresses are kept for the current and the previous month only. Once a month
is older than that, its lists are reduced to the counts the published figures
use (devices per month by address type, category, source and channel, and how
many were heard on two different days) and the addresses are deleted. The
previous month is kept whole so that the share of devices heard again from
one month to the next can be measured; a source whose ids change often shows
almost none. The service checks every six hours, so a month's addresses go
within a few hours of the end of the following month.

Some published figures can only be computed from the addresses, and until
7 October 2026 they were lost with them. From that day each month is reduced,
before its addresses are deleted and in the same step, to what those figures
need as well:

- **Systems per aircraft** (section 1), as published: aircraft on one, two,
  and three or more systems per category, those with a radio and a phone
  app, the combinations of systems shared by at least 5 aircraft and the
  rest pooled, and the ADS-L transmitters that also send FLARM or FANET.
- **Return**: of the devices heard on each source in the month, how many
  were heard again on it the month after. The month after is never older
  than the previous month, so both still hold their addresses at that
  moment.
- **Circling per pilot** (PATTERNS.md, section 2): how many aircraft had 1 to 4, 5 to
  9, 10 to 19 and 20 or more thermals, in tenths of their right-hand share,
  and the sums the preference test is computed from (the variance expected
  by chance and the observed one, the aircraft at 80% or more on one side
  and the number chance would give), so that the test is still answered for
  the month. The thermals per aircraft and day are then deleted.
- **Routes of powered aircraft** (PATTERNS.md, section 6, from 7 October
  2026): the flights and distinct aircraft per pair of aerodromes and month.
  The routes per address and day are then deleted.

Months archived before 7 October 2026 were reduced without these, and have
neither.

**Monthly snapshots.** From 7 October 2026, the night the last day of a month
is computed (section 10), the data of every statistics endpoint is stored as
it stood then, with the commit of this file and of the code in force: what
the page showed for that month, frozen. Later changes to a rule change the
live figures, never a snapshot, so a trend over months can be read on
figures computed under the rules of their own time, and the commit says
which. Snapshots are published as downloads under the same licence as the
other data. A month whose last night is computed again has its snapshot
replaced.

The plan was to keep nothing of the feed beyond the counts above, and the
first weeks showed what that costs. Several measures had to be redefined once
the data showed what they were really measuring. Question 2 first compared
sources by the distance an aircraft flew between two packets, which mixed in
its speed and judged each app by the interval its makers chose; on 5 October
2026 it became the time without signal beyond each source's own cadence. On
6 October the sectors of the reception pattern were turned by 15 degrees so
that the nose falls in the middle of one. Every such change restarted its
measure from zero, because counts already stored cannot be recomputed in a
new way, and a feed this varied (a dozen systems, each with its own cadence,
quirks and ways of failing) keeps producing cases that only real data
reveal.

From 6 October 2026 the service therefore keeps the feed it receives for four
days, so that a new or corrected algorithm can be run on real data before it
replaces the old one. It is a tool for the setting-up of the measures, and
its size on disk is the price of that. It is not designed to retain data.
From 9 October 2026 the files are kept for seven days instead of four,
because while the measures are being set up a correction has to be tested
against more than three days of traffic, and a day it changes has to be
recomputed before its files are gone. From 24 October 2026 they are kept
for 30 days, on a server with the disk for it, so that a correction found
within a month can still be recomputed from the recording. Nothing older
than 30 days exists, and fewer days are kept when the disk runs short: from
25 October 2026 the oldest hours are deleted whenever less than 10 GB is free,
down to the last two days, since a summer day may hold several times the feed
of an October one.

The recording holds the lines of the OGN feed as they arrive, with their time
of reception, limited to positions inside 35–72° N and 25° W–45° E until
21:17 UTC on 24 October 2026 and from the whole world after it, together
with the receiving stations' own reports. ADS-B packets from airliners are
left out: those that declare a jet, fly above 15,000 ft or faster than
200 kt, or are reported on the ground, where an airliner taxis. So is every
packet from a device that asks not to be tracked, in its own id or in the
OGN device database. The files stay on the server,
readable by the service account alone; each hour is compressed once it is
over and deleted after 30 days (seven until 24 October 2026). Apart from the live map and the device
check, which show single aircraft as the OGN feed itself does, only the
aggregates of this method leave the server.

The recording was meant to be switched off once the measures had settled.
From 7 October 2026 it stays on, because the measures of section 10 are
computed from it: each night a batch reads the previous day of the recording
once and keeps only its aggregates. Some of those questions need a whole day
of an aircraft's positions at once (where a thermal begins and ends, whether
an aircraft sat still for half an hour), which the live service cannot hold
in memory for every aircraft. The batch itself needs only the last day and a half;
the rest of the retention is there to recompute a day.

## 10. Measured each night from the recording

From 7 October 2026 some measures are computed once a night, at 01:30 UTC,
from the recording of the previous UTC day (section 9), and only their
aggregates are kept. The same run computes the measures of PATTERNS.md,
and writes them apart: the tables of this file first, those of PATTERNS.md
second, in two transactions, so a failure of either leaves the other's
figures of the day written, and the day's record says what failed (from the
evening of 7 October 2026). They answer questions that need a whole day of an
aircraft's positions at once. The rules of sections 1 and 2 apply unchanged:
the same sources and exclusions, the time written in the fix, the 5-minute
rules for stale and future fixes, the airborne speeds per kind and FLARM's
0, the implausible segments and fixes and the limits of every kind (from
9 October 2026), one timeline per 24-bit address for flying time, with
FLARM's random addresses joined into one address per chain (section 1,
from 15 October 2026). Devices whose owners asked not to be tracked are never recorded.

**How a night runs.** Several rules judge an address or a station on its
whole day, and the measures need the verdict from the day's first packet:
a fix at 08:00 is kept or dropped by how that station behaved until
midnight, and an aircraft is counted in its day's category from its first
fix. The run therefore reads the day's recording three times, in this order.

1. **Chains.** FLARM's random addresses are joined into chains (section 1).
2. **Verdicts.** One read of every position decides, for the whole day:
   the category each address declares most often on each system (below);
   which streams are impossible, which needs that category, since the
   limits depend on it (section 1); which (address, station) pairs send
   garbage positions, and which stations had a clock fault (section 1).
   This pass keeps only what the verdicts need, and took about 17% of the
   run on 31 October 2026.
3. **Measures.** Every measure of this section and of PATTERNS.md, line
   by line, with the verdicts applied as exclusions, and at the end the rows
   of each table. About 80% of the run.

One rule differs from the live measures. These take the category of every
packet; the nightly measures take, from 7 October 2026, the category the
address declares most often on that system that day, ADS-B's 0 left out of
the vote. The raw recording of 6 and 7 October 2026 showed why: 0.22% of
FLARM packets and 1.3% of PilotAware's declared another category than the
rest of their address's packets, half of them came through ten receivers of
nearly two thousand, and they carried the 65,536 m altitude 250 times and
the 500 km/h jumps 20 times as often as the other packets. Where the same
fix reached the feed through several receivers, the others carried the
usual category in seven cases out of ten. So a stray packet is a reception
fault far more often than a change of aircraft, and following it would move
a segment, a thermal or a drone into another kind. FANET's switch between
paraglider or hang glider and static object is its ground mode, a real
change, and is kept packet by packet. In the live measures the strays moved
0.09% of the flying time to another kind on those days, and 1% to 3% of the
time of drones.
ADS-B stays out of every flight measure, and appears only as the other
aircraft in the drone encounters of 10.1, where an aircraft with ADS-B Out is
exactly what a drone pilot should know about.

A fix belongs to the UTC day written in it. A segment that begins before
midnight UTC and ends after it is not counted; at that hour it is one to
three in the morning across Europe. The data-quality checks of 10.4 are
counted by the time of reception instead, since a wrong clock is what some
of them count. A day missing hours of recording, because the service was
stopped, is computed from the hours there are, and the figures list the
hours that were missing.

How light aviation flies, as opposed to how visible it is, is measured on
the same feed by the same nightly code and described apart, in
[PATTERNS.md](https://github.com/rsaccani/ec-monitor/blob/main/PATTERNS.md): when each kind flies, circling direction,
thermals, height above the ground through the day, flights, launches and
wave. The split was made on 7 October 2026, because those are different
questions with their own readers, and this file is the method for
electronic conspicuity; the hours of the day and circling direction were
first published here, as sections 10.1 and 10.2 (commit 7d04511, the same
day). What stays here is what concerns conspicuity: drones, encounters
between aircraft, parked transmitters and the quality of the data.

### 10.1 Drones (Question 7)

The question: how much do drones fly where light aircraft fly, how low and
how fast, how far from their pilots, and how often they come close to a
crewed aircraft.

A device declaring category 13 (unmanned aircraft) on any source, or any
device on Remote ID, **declares a drone**. Its flying time follows the
timeline of section 1 with the airborne rule for kinds without a speed of their
own (section 1: at least 10 km/h at either end of a segment), so a hovering
drone counts only while it moves, and the time is a lower bound.

**Which declared drones are drones** (from 7 October 2026, before any figure
of this question was published). The category is a setting of the device,
and the first day of data showed crewed aircraft among the addresses that
sent it: of 145 addresses with a category 13 on 6 October 2026, 13 were also
heard on ADS-B with the emitter category of a crewed aircraft, and others
were in the OGN device database as an ASK-21, a Cessna 172, a DR-400 and the
like. On that day all 11 of the 13 that sent a category 13 in time to be
used turned out to be strays (below); the rule that follows exists for the
crewed aircraft whose device is set to drone for good. How they fly cannot
separate them, since a fixed-wing drone flies like a light aircraft: speed,
height and a take-off roll decide nothing. Two
declarations made apart from the device's setting can. The ADS-B emitter
category is set in the transponder by whoever installed it, and does not
depend on how the FLARM or other device was configured. The aircraft type
in the OGN device database is entered by the owner, and can be stale: a
FLARM moved from a glider to a drone keeps the glider's entry until somebody
changes it. Since the device setting can be wrong and the database entry
can be old, neither decides alone, and the flight breaks a tie between them
only in one way: a thermal (two full turns to one side gaining at least
50 m, as in PATTERNS.md, section 2, from 8 October 2026), which a
drone does not fly.

An address declares a drone for the day only when 13 is its majority
category (section 10) on at least one of its systems. On 6 October 2026,
55 of the 145 addresses that sent category 13 at all sent it in one packet
only, every other packet of theirs declaring another kind of aircraft, and
11 more in 2 to 9 packets: packets decoded wrongly, not devices set up as
drones. Such an address is **stray**, counted on the data-quality page and
nowhere in this question; under the majority rule its time is filed in the
flying time by hour (PATTERNS.md, section 1)
under its usual category. (The first version of this test, the same day,
required category 13 in at least half of the address's packets over all
its systems.) Each address that
does declare a drone is classed once the whole day is in. The figure gives
the order of the tests, from the declarations to how an uncertain drone flew;
the first that matches decides, and the text below holds the exact rules and
prevails where the two differ.

![Order of the tests: Remote ID confirms a drone; without a majority of category 13 the address is stray; crewed evidence takes it out; an unmanned declaration elsewhere confirms it; the rest is uncertain and is sorted by how it flew into shared address, not judged, probably crewed, probably a multirotor, probably a fixed-wing drone, or still uncertain.](img/drone-classes.svg)


- **Crewed** when its ADS-B packets carry the emitter category of a crewed
  aircraft (A1 to A7, B1 to B4), or when the database gives it a crewed type
  (glider, plane, ultralight, helicopter) and it flew at least one thermal
  that day, or when, without a database type, it flew a thermal that gained
  at least 100 m on a day whose largest distance from the start of a
  session (below) exceeds 100 km (added the same day): a drone loitering
  over a point turns, but it does not climb in circles on a cross-country
  of a hundred kilometres, which is what a glider or a paraglider does. It is left out of every measure of this question, and counted
  per system on the data-quality page (10.4), by which evidence.
- **Confirmed drone** when its ADS-B emitter category is B6 (unmanned
  aircraft), or when the database gives it the drone type. A device heard on
  Remote ID is a confirmed drone on its own, before every other test: it is
  the broadcast identification the EU rules define for drones (Regulation
  (EU) 2019/945), sent by drones and their add-on modules, and a crewed
  aircraft has no reason to carry one (decided on 7 October 2026; the
  first version of this rule, the same day, left Remote ID without a
  database entry uncertain).
- **Uncertain** otherwise: no ADS-B emitter category (an ICAO address
  without one included) and no database type, or a database type that
  disagrees with the device and a flight with no thermal to settle it.
  Uncertain drones stay in the question, counted apart from the confirmed
  ones.

The stray test comes before all of this, so a crewed aircraft that sent a
single category 13 counts as stray. Crewed evidence is read next, so an
address with evidence of both kinds counts as crewed. A crewed aircraft's
flying time is filed in the flying time by hour (PATTERNS.md, section 1)
under unknown category rather than as a drone,
since neither the transponder nor the database gives an OGN category. The database is honoured as everywhere: a device whose owner asked
not to be tracked is left out, and the type of one not to be identified is
not used.

**How an uncertain drone flies** (from 9 October 2026). An uncertain drone
is sorted further by how it flew that day, which is weaker evidence than any
of the above and is used only where none of it decided: a confirmed drone
stays confirmed, and an address with crewed evidence stays out, however
either flew. Impossible tracks are taken out first, for every aircraft
(section 1). The fixes left are read once the day is in, the airborne ones
being those at 10 km/h or more or more than 20 m above the terrain model,
and the first rule that matches decides:

1. Impossible tracks, section 1, for every aircraft. And, from 9 October
   2026, a **shared address**: an address-day with at least 3 impossible
   jumps of more than 50 km and at least 3 switches, a switch being two
   consecutive kept fixes more than 20 km apart. Such an address carries
   other aircraft far away besides the drone, and section 1 drops only the
   fix that a jump reaches, so another aircraft that stays on the address
   for minutes is kept whole. 50 km is more than eight minutes of a drone at
   its 350 km/h ceiling, which no GPS error makes, and three jumps keep a
   single corrupt packet from sinking a genuine drone. A shared address is
   set aside like crewed evidence and counted only in its own class.
2. **Never above 30 m**: not judged, since a drone on the ground and a
   crewed aircraft taxiing look alike.
3. **Probably crewed**: it began or ended within 1 km of an aerodrome and
   flew at a median speed of at least 80 km/h or for 5 minutes more than
   500 m above the ground; or it flew 5 minutes above 500 m anywhere; or its
   median speed was at least 100 km/h and it rose at least 300 m above the
   ground. Five minutes above 500 m is far above the 120 m of the open
   category, and a light aircraft on a circuit does it in every circuit.
4. **Probably a multirotor**: it stayed under 500 m, nine tenths of its
   speeds were under 120 km/h, and it either hovered for 60 seconds (under
   5 km/h more than 20 m above the ground) or climbed through 30 m above the
   ground at under 15 km/h within 2 minutes of its first airborne fix, a
   vertical take-off that no aeroplane makes.
5. **Probably a fixed-wing drone**: under 500 m, a median speed of 40 to
   130 km/h, never more than 5 km from its first airborne fix, and at least
   2 minutes in the air.
6. Otherwise it **stays uncertain**.

The rules were drawn on 6 and 7 October 2026, when the exploration of every
address-day with drone evidence found that the fast "uncertain" time which
looked crewed came almost entirely from 7 address-days with impossible
tracks (15.8 h, heights up to 65 km above the ground, speeds up to
980 km/h), and that no uncertain address-day flew like a light aircraft,
none with an aerodrome circuit and none more than 5 minutes above 500 m. On
the confirmed drones rule 3 would have called 2 of 26 crewed, a UAV-declared
ADS-B emitter flying from aerodrome to aerodrome at 200 km/h and 1,588 m and
a drone of the device database at 91 km/h: flight cannot separate a
fixed-wing drone from a light aircraft, which is why it never overrides a
declaration. Each class is published beside the others, and a probably
crewed drone stays in the question's figures, counted apart, so that a
reader can leave it out. Before the shared-address rule below, the classes held 56 uncertain
address-days (19.7 h) on 6 October: 17 never above 30 m (0.3 h), 4 probably
crewed (6.2 h), 25 probably multirotors (10.3 h), 3 probably fixed-wing drones
(2.1 h) and 7 still uncertain (0.8 h); and 43 (11.7 h) on 7 October: 13, 1
(2.4 h), 16 (5.1 h), 4 (2.3 h) and 9 (1.9 h). The exploration had found no
uncertain address-day flying like a light aircraft once the impossible ones
were left out whole; with only the impossible fixes dropped, 4 address-days of
6 October and 1 of 7 October came out probably crewed. All five were shared
addresses: a device declaring a drone under 125 m above the ground in an
area 15 to 30 km across, and under the same address, mostly through one
receiver, tracks of gliders, powered aircraft and helicopters 100 to 600 km
away at up to 9 km of altitude, which supplied every crewed trait. The
shared-address rule took them out with 1 more of 6 October and 1 of
8 October: 5 address-days (6.2 h), 1 (2.4 h) and 1 (1.3 h) on 6, 7 and
8 October, and no multirotor, fixed-wing or low address-day. On those three
days every shared address had at least 9 jumps over 50 km, and no confirmed
drone had one. One other uncertain address-day of 7 October had 26, each a
single corrupt fix that section 1 dropped together with the fix after it, so
its kept track never switched, no foreign aircraft entered it, and it stays
in its class with no flying time. Probably crewed then held none on
6 and 7 October and 1 on 8 October (1.1 h, a single coherent track at a
median of 142 km/h and up to 425 m above the ground).

Each airborne segment is filed by the **1-degree cell** where it began
(about 110 by 77 km at the latitude of the Alps; a finer map of so few
devices could point at one operator), by **height above the ground** (0–50, 50–120, 120–300, above
300 m, from the terrain model of section 3; 120 m is the ceiling of the
open category in the EU rules for drones), by **speed** (the mean of its two
ends: under 20, 20–50, 50–100, over 100 km/h), and by the set of systems the
drone's address was heard on that day (platforms that only relay others are
left out).

**Extent.** For each drone and day, the largest distance from the first fix
of a session to any later fix of it (sessions end at a silence over 20
minutes), in bands of under 1, 1–3, 3–10 and over 10 km. The first fix is
taken as where the remote pilot stands, who must keep a drone in the open
category within sight, a few hundred metres for a small one. An extent above
1 km therefore **suggests** flight beyond the line of sight; it cannot prove
it, since the pilot may move or have observers, and the first fix may come
after take-off. A session is used rather than the whole day so that an
operator who flies at two sites is not counted as one flight between them.

**Encounters.** A drone fix and a fix of a crewed aircraft in flight
(categories 1 to 9, at the airborne speed of its kind, any source including
ADS-B) within **10 seconds**, **1 km** horizontally and **150 m** vertically,
both with an altitude. One encounter is counted per pair of aircraft in 10
minutes, filed by its closest horizontal distance (under 300, 300–600,
600–1,000 m), the kind of the other aircraft, the systems each address was
heard on that day, and whether the two share at least one of them. Sharing
a system means both were heard on it by the network. Whether either could
have shown the other to its pilot depends on what each device decodes and
displays, which the feed does not say, so nothing more is claimed from it.

**Where** (from 9 October 2026). Each encounter is also filed by the
1-degree cell of the point midway between the two aircraft at its closest
approach, the cells of the drones' flying time above, so that a map can set
the encounters of a cell against the drone time flown there. The cell is as
coarse as the rest of this question for the same reason: drones are few, and
a finer one could point at one operator. From the same day each encounter
also carries the relative speed and the geometry at its closest approach,
in the bands of section 10.2, when both the drone and the other aircraft
sent a course and a speed, and one that looks like a single aircraft under
two addresses is left out by the rule of section 10.2. Days computed before have no cell;
their rows stay as recorded, counted in every figure that does not ask where,
until a day still in the raw recording (kept 30 days) is computed again.

### 10.2 Sharing the air: crewed aircraft of different kinds (experimental)

The question: how often do aircraft of different kinds, free flight,
gliders, powered aircraft and helicopters, come close to each other, and on
which systems is each of them heard when they do. It is published, from
7 October 2026, on an experimental page beside the drones of Question 7.

One aircraft is one 24-bit address. Its kind is the category it declares
most often that day over all its systems, ADS-B included (ADS-B's 0 left
out of the vote): free flight (paraglider and hang glider), glider, powered
aircraft (tow plane, powered, jet) and helicopter. Every source counts,
ADS-B included, one fix per address and second, and both aircraft must be
airborne at the speed of their kind (section 1). An **encounter** is a fix
of each within **10 seconds**, either within **1 km horizontally and 150 m
vertically** or, the second threshold, within **300 m and 100 m**. One is
counted per pair of aircraft and threshold in 10 minutes, filed by its
closest horizontal distance, by the closing speed at that moment (the
difference of the two velocities: under 50, 50–100, 100–200, 200–400, over
400 km/h), by the systems each address was heard on that day, and by
whether the two share at least one radio system (ADS-B counts as one) or
any system at all. Until 9 October 2026 two aircraft of the same kind were
left out, since the question began with kinds that fly under different
rules and carry different equipment.

**Same kind** (from 9 October 2026, decided with Rodolfo). Two powered
aircraft or two helicopters count as well, and are published apart from the
pairs of different kinds, so that those keep their meaning. Two free-flight
aircraft and two gliders still do not: two paragliders 200 m apart in one
thermal, or gliders circling in a gaggle, are how those kinds fly, and on a
good day they would outnumber every other encounter put together without
saying anything about sharing the air. A paraglider and a hang glider are
one kind here, free flight, so they are left out together. The rule for
flying together below applies to the same-kind pairs as to the others, and
is what keeps a formation, a pilot with two devices and a tug with the
glider it tows out of them.

**Geometry** (from 9 October 2026, decided with Rodolfo). Each encounter is
also filed by the angle between the two ground tracks at its closest
approach: **same way** under 45 degrees, which includes one overtaking the
other, **crossing** from 45 to 135, **head on** over 135, and unknown when
either aircraft sent no course or a speed of zero. The closing speed above,
the difference of the two velocities, stays beside it, and the two are
meant to be read together. Same way is not the benign case it sounds:
in an overtake the slower aircraft cannot see behind it, and the faster one
sees an almost motionless dot ahead, the hardest thing for an eye to pick
out, which is how a Cessna struck a paraglider from behind in a recent
accident, at a very high speed difference in the same direction. What the
pilots have is time: at a closing speed of v km/h two aircraft cover the
last kilometre in 3,600 / v seconds, 25 s at 145 km/h and 9 s at 400, while
the FAA puts the time needed to see another aircraft, recognise it and
avoid it at about 12.5 s. The course is the one each fix carries, a
moment's heading over the ground, except where the device sends rarely:
the phone apps that send a position every 150 m or so give a course that is
only approximately the one at the closest approach, and the geometry of
their encounters is approximate in proportion.

**Where** (from 9 October 2026). Each encounter is also filed by the
0.25-degree cell (about 28 by 19 km at the latitude of the Alps, the cells
of the thermals in PATTERNS.md, section 3) of the point midway between the
two aircraft at its closest approach. Beside it is recorded the
denominator, the flying time of each kind per cell and day over the same
fixes the encounters are looked for in (every system, one fix per address
and second, airborne at the speed of the kind, the kind as above), with the
number of distinct aircraft. From 10 October 2026 (recomputed from 6
October) drones are filed there too, as kind `drone`: the confirmed ones
(section 10.1) and the uncertain ones whose flight class that day is
probably multirotor or probably fixed wing, with set-aside and shared
addresses left out as in every drone measure. They feed the traffic map on
the patterns page and no crewed encounter rate. The time between two consecutive fixes counts
only when they are at most 2 minutes apart, filed by the cell of the first:
an encounter can be seen only while both aircraft are heard, and only
airborne fixes enter, so a longer silence may hide a landing. A cell with
many encounters for its hours is a place where aircraft come close more
often than the traffic there explains, which is the point of the map; a
cell flown by a handful of aircraft gives a rate of chance, and the pages
leave out cells below a minimum number of aircraft. Days computed before
have no cell and no flying time per cell; their rows stay as recorded,
counted in every figure that does not ask where, until a day still in the
raw recording (kept 30 days) is computed again.

**Flying together.** A pair that stays within 300 m at a relative speed
under 20 km/h for at least 60 seconds (contacts at most 20 s apart) is
flying together: an aerotow, a formation, or one pilot carrying two devices
under two addresses. None of its encounters count that day, and the tows
among such pairs are counted as launches (PATTERNS.md, section 7). Crossing at
100 km/h, two aircraft stay within 300 m for about 20 seconds; a tow lasts
minutes. The first count of these encounters, the same day, showed why the
rule is needed: the close encounters between gliders and powered aircraft
had a median closing speed of 7 km/h, and 212 of 259 were under 100 m. A
second rule, kept beside it, catches pairs within 300 m for more than
5 minutes over more than 3 km whatever their relative speed.

**Refinements of 27 October 2026 (decided with Rodolfo).** Crewed encounters are
experimental and not presented on the site. From this date the two aircraft of an
encounter are measured at the same instant, that of the earlier of the two fixes, and
the other aircraft is placed there between its own two fixes A and B (the distance, the
vertical separation and the midpoint all come from those positions). The placement is
two-ended: the blend, weighted by the time to each fix, of the arc projected forward from
A and the arc projected backward from B, each along its course at its speed and turning at
the rate it declares, else at the rate derived from its course change (for B, from B and
the fix after it, else from A and B), else straight. Where neither end turns faster than
3 degrees per second (`STRAIGHT_DEG_S`) the line between the two fixes is used, and where
B has no course or speed the arc from A alone. Altitude is interpolated linearly. Fixes
more than 120 s apart are not interpolated. The two-ended blend was chosen on dense tracks
of 22 and 24 October 2026 (10.8 million fixes, windows of 10 to 240 s removed and the
placement compared with the true track): an arc from one end alone drifts out of a circle
that ended inside the gap (gliders at the wide threshold, 60 s windows: wrong in 6% of the
cases with the line, 21% with one arc, 6% with the blend), and the blend keeps the gain of
the arc on the close threshold for gliders. The history that lets an aircraft be placed is
kept for the comparison window plus 30 s (`HIST_SLACK_S`), because the other aircraft of a
comparison may already have newer fixes than the one being processed, packets arriving out
of order across receivers; with the window alone its fix at the instant had been dropped.

Four rules apply to each encounter once it is closed. Two helicopters both under
40 km/h are left out (a base at work); a slow helicopter beside any other kind stays.
An encounter between two aircraft going the same way (under 45 degrees) at under
40 km/h apart, within 300 m, in contact for 60 s or 15 distinct seconds, or within
50 m, is left out as one aircraft on two systems or a formation the pair rules
missed; a same-direction overtake is therefore not an encounter (decided with
Rodolfo). An encounter placed between fixes 10 s or more apart is kept and judged
by projection: from the earlier fix, along its course at its speed, turning at the rate
it declares, else at the rate derived from its course change since the fix before it,
else straight, to the time of the later fix. It is reliable when the projection misses
by less than half the encounter's closest distance, and uncertain otherwise. It is also
uncertain when the gap between the fixes exceeds the limit of the aircraft's kind
(`SPARSE_LIMITS`, seconds at the close and at the wide threshold): glider 20 and 45, tow
plane 20 and 30, helicopter 30 and 45, paraglider 30 and 90, hang glider 10 and 20,
drone 45 and 60, powered aircraft and every other kind 20 and 45. A limit is the largest
window whose placement was wrong in under 5% of the dense cases that the projection
accepted, wrong meaning a horizontal miss over half the threshold (150 or 500 m) or a
vertical one over half the vertical threshold (50 or 75 m). A track that begins inside
the comparison window is not projected backward: the encounter is not found. An
aircraft that has a fix at the instant itself is judged by the gap since its fix before,
and one heard for the first time at that instant, or for the first time in more than two
minutes (the limit between two fixes above), counts as sparse beyond every limit:
until 29 October 2026 such a fix counted as no gap at all, which called "dense" two
aircraft heard once each in the same second (Iceland, 26 October 2026).

**Drones in encounters** (27 October 2026, decided with Rodolfo). Encounters between a
drone (category 13, remote ID included) and a crewed aircraft are filed with the crewed
ones, as kind `drone`, at the same thresholds and with the same placement and rules; a
hovering drone beside a crewed aircraft is the case of interest, so a drone counts as
flying at any speed, and the slow-helicopter rule applies to two helicopters only. The
crewed aircraft must be airborne by the flying rule of its category. Two drones are never
compared (one operator often flies several). A drone under 5 m above ground
(`DRONE_GROUND_M`) is on the ground and is not compared; where the terrain model gives no
height the fix is kept. An address with crewed evidence, or a stray one, is set aside as in
every drone measure (10.1). The flying time of drones is not filed from these fixes, since the
drone measures file it with their evidence. From the day `DRONE_ENCOUNTERS_UNIFIED_FROM` (27 October 2026) this is the only
detector of encounters between drones and crewed aircraft: the earlier one, which compared
the fixes within 10 s, 1 km and 150 m without placing them at one instant, no longer runs, and
`daily_drone_encounters` holds the days before that day only (its rows are kept; it is no longer
written). The API of the drone measures (`drones_stats`) reads that table for the earlier days and
the drone rows of `daily_crewed_encounters` (wide threshold, kind_a `drone`) from the switch day on,
in the same fields. The new rows carry the drone's evidence (`drone_evidence`, filed in the key beside `reliability`:
dense, reliable or uncertain, as judged above, for every encounter) but no flight class (None in the
API; the set-aside addresses are already out of them), give the crewed aircraft as its kind and not its OGN
category (the category that stands for the kind is returned: glider 1, powered 8, helicopter 3,
paragliders and hang gliders 7), and put the encounter in the 1-degree cell that holds its
quarter-degree cell.

**Probably one aircraft under two addresses** (from 9 October 2026, decided
with Rodolfo). An encounter whose closest approach is the same way (the two
tracks within 45 degrees), under 150 m apart and under 20 km/h relative is
left out, however briefly the two were in contact, and counted per kind pair
and day as a data-quality figure instead. At 20 km/h two real aircraft that
close stay side by side for more than 25 seconds, which only a formation or
a tow does, and those are left out by the rule above. On 7 October 2026 the
pattern made most of the same-kind encounters and 135 of the 165 close
encounters between gliders and powered aircraft: a median relative speed of
4 km/h, 16 to 140 m apart, one encounter per pair across hundreds of
distinct pairs. That is what a device changing its address in flight, or one
aircraft heard under two addresses on two systems, would produce, and it is
probably what these are; it has not yet been verified device by device. An
overtake at a real speed difference, 145 km/h say, is untouched, and so is
an encounter without a velocity for both aircraft, where the rule cannot be
applied. The same rule applies to the drone encounters of section 10.1.

**What this measure cannot see.** An encounter is counted only when both
aircraft transmit something the OGN network hears. The encounters most
likely to end in a collision, where one of the two aircraft is invisible to
the other because it carries nothing or nothing compatible, are therefore
outside the measure by construction, and so are aircraft no receiver hears.
The figures are a floor on how often aircraft of different kinds come
close, never an estimate of the risk. Nor does sharing a system mean that
either aircraft could have warned the other: a warning needs receiving
equipment that decodes the other's signal and shows it to the pilot, and
which devices receive which systems is a separate question, to be answered
from the manufacturers' documentation in a table of its own. Shared
systems are reported as a fact about the network, nothing more.

Encounters are published as monthly aggregates by kind pair, band and
systems, and from 9 October 2026 by 0.25-degree cell, never as events,
dates or times, so that no encounter between two identifiable aircraft can
be read from them. The cells carry the number of aircraft that flew there
for that reason as well: a month's encounters in a cell flown by two or
three aircraft would name them to anyone who knows the place.

From 27 October 2026 the nightly also writes one row per kept encounter to
`daily_encounter_events`, from the same encounter objects as the aggregate, so
that the events of a day, summed per threshold and pair of kinds, equal its
`encounters` exactly. A row carries the instant of the closest approach to the
second (UTC), the kind and systems of each aircraft, its placed position
(five decimals) and altitude, its height above the terrain model, and the
values of the encounter: horizontal and vertical distance, seconds from 1 km
to the closest approach and under the threshold, crossing angle and relative
speed, geometry, whether each aircraft was turning at 3 degrees a second or
more, which was above, the interval of the fixes each position was placed
from, reliability and the projection miss of sparse fixes, drone evidence and
the shared-system flags. It carries no address, hash or registration, and
nothing links two events of one aircraft. The instant and the two placed
points are what a private tool uses to find the scene again in the raw feed
while that exists (30 days): it looks for a pair of aircraft of the right
kinds at that instant within 30 m of the points. Once the raw feed is gone
this monitor can no longer link the row to an aircraft. No public endpoint serves this
table, so the paragraph above about publishing encounters only as aggregates
still holds. The table has no retention step, since it holds no identifier.

### 10.3 Parked aircraft transmitting

The question: how much of each system's traffic comes from aircraft sitting
on the ground with the transmitter on. A parked transmitter uses airtime that
aircraft in flight share (FANET slows every device in range down as their
number grows, section 2), drains a battery, and shows on other pilots'
displays as traffic.

An aircraft counts as parked when it declares a crewed category (gliders to
jets, categories 1 to 9) and all its fixes on one system stay inside a box
whose diagonal is under **100 m** for at least **30 minutes**, with no
silence over 20 minutes and no change of category, and the median of its
height above the terrain model, read once a minute, lies between **−60 and
+60 m**. The box is twice the position noise of a phone, and smaller than
any field anybody taxis or ground handles in; half an hour excludes a
briefing or a launch queue; the height band is the error of the terrain
model near relief (section 3) with the altitude offsets seen on the ground,
0 to +8 m on every system. A paraglider or hang glider pilot waiting at
take-off with the instrument on for half an hour is counted too.
ADS-B is left out, since the recording drops ADS-B surface reports
(section 9). Per day, system and category the data keep the parked aircraft,
the seconds and the packets received.

### 10.4 Data quality

The question: which errors in the feed come from the way a system or a
receiver is set up, and could be fixed by whoever runs it. Findings are
published per system and per OGN receiver, by name; devices appear only as
counts (decided on 7 October 2026). Each check is a count over a stated
total, per day.

Per system:

- **Fixes more than 60 seconds late** on arrival, and **fixes more than
  5 seconds ahead** of their arrival, of all fixes: a clock that is wrong, or
  positions held back and sent in bursts. The measures already ignore fixes
  more than 5 minutes late (section 1).
- **Altitude of 60,000 m or more**, of the fixes with an altitude: 2¹⁶ m,
  65,536 m, is what a small negative altitude becomes in an unsigned 16-bit
  field. **Altitude exactly 0**, of the same: usually no altitude, sent as
  zero.
- **Positions within 1 degree of 0,0** and **positions without a time**
  (the time field sent as underscores), of all position packets.
- **Heading over 360 degrees**, of the fixes with a course.
- **Free-flight fixes beyond what a paraglider or hang glider can do**
  (section 1), of the free-flight fixes.
- **Addresses with 3 or more jumps** over 500 km/h and 2 km between
  successive fixes, of the addresses on the system: one address shared by
  several devices, or corrupt positions.
- **Devices changing category within the day**, of the devices declaring
  one, counting only categories declared in at least two packets. A FANET
  instrument switching between paraglider or hang glider and static object
  is its ground-tracking mode after a landing, counted under a check of its
  own.
- **Devices declaring a drone** (10.1), of the addresses that sent
  category 13 on the system: those where it was a stray packet, those with
  crewed evidence, in all and by evidence (ADS-B emitter category, database
  type with a thermal, climbing thermal on a long day), those confirmed, and
  those left uncertain, with how many of these have a crewed database type
  and no thermal.
- **Stray categories**: packets declaring another category than their
  address's majority on the system that day (section 10), of the packets
  declaring one; ground mode and ADS-B's 0 are not strays.
- **Impossible tracks** (section 1, from 9 October 2026), so that what the
  limits take out stays visible: the fixes beyond their category's limits,
  of the fixes reaching the measures; the seconds of the segments excluded
  as impossible, the 500 km/h rule included, of all the seconds between
  successive fixes of an address, each segment filed under the system of its
  second fix; the streams set aside for the day, of the streams; and the
  seconds between the fixes of those streams, of the seconds of all streams.
  These four are filed by the time written in the fix, like the measures
  they are taken out of.

Per receiver, from its own position reports and from the radio packets it
forwards (the receiver is the last element of the packet's path; ADS-B is
left out):

- **Moved**: its reported position more than 2 km from its first report of
  the day. A receiver in a car, or one whose configured position is wrong
  part of the time, places the aircraft it hears wrongly whenever their
  position is decoded from its own (section 1).
- **Altitude**: the median of its announced altitude more than 500 m from
  the terrain model under it.
- **Late**: more than 5% of the packets it forwards (at least 100) more than
  60 seconds late.
- **Stray categories**: 2% or more of the radio packets it forwards (at
  least 1,000 with a category) declare another category than their
  address's majority. The median receiver was at 0.01% on 6 and 7 October
  2026 and the worst two near 45%; 2% is two hundred times the median and
  still catches a station whose strays are a minority of its traffic.
- **Altitude offset**: FLARM devices send their height above the ellipsoid
  and the receiver converts it to height above sea level. For every FLARM
  fix heard by two or more receivers, the altitudes they forward are
  compared. A receiver's offset is the median of its differences with the
  others; a receiver heard mostly beside one faulty neighbour would show that
  neighbour's error reversed, so the figure kept is the median against the
  partners whose own offset is within 20 m. Flagged above **20 m**, with at
  least **50** fixes shared with such partners. On 3 October 2026 two
  receivers showed +41 to +48 m, the size of the geoid above the ellipsoid in
  central Europe, as if they did not convert.

Receivers are listed only when flagged, beside how many were judged.

### 10.5 Ground stations

The question: is each ground station that feeds OGN working as it should,
and can whoever runs it see what to fix? The page is meant for station
operators, and for regulators who want to see that the quality of the data
is checked, by stated rules, every day. Decided on 17 October 2026.

A **station** is a name that sends receiver beacons: OGN receivers, and
FANET ground stations such as GXAirCom, which send the same beacons and
carry traffic into OGN; the kind is told from the software version in the
status beacon. Stations are taken in when they report a position in Europe
(sections 3 and 9) or forward a packet of an aircraft there, and from
25 October 2026 anywhere in the world (section 1, "Area"). Names are compared
case-sensitively, since two stations can differ only by case. Aggregators
that appear as the last element of a path without being a station
(SafeSky's link) are left out.

For each station and UTC day the nightly batch keeps one row, held
indefinitely, since it holds public station names and technical figures
only:

- **Availability**: the share of the day not inside a silence of more than
  15 minutes between its beacons, position or status (a station beacons
  every 5 minutes), counting the time before its first beacon and after its
  last. Shown, and never a fault by itself: a station on a mountain run from
  a solar panel may rightly sleep at night.
- From the **status beacon**, the last value of the day and the median:
  software version, NTP offset (ms), CPU temperature, RF noise above the
  receiver's reference (dB), the manual and automatic frequency corrections
  (ppm), whether a geoid separation is declared (`EGM96`), and the
  receiver's own estimate of the signal of the aircraft it hears, scaled to
  10 km (dB). The OGN receiver FAQ puts a good station at about 20 dB at
  10 km, and 23 to 26 dB with a good preamplifier.
- **Traffic**: aircraft heard and radio packets forwarded. The recording
  leaves out airliners, jets and devices that ask not to be tracked
  (section 9), so both are lower than what the station really carried.
- The **five receiver checks of 10.4** (moved, altitude, late, stray
  categories, altitude offset), with their values.

A **maintenance note** is open on a station's card for the day whenever a check of 10.4 applies to it, or when one of these figures crosses its threshold. These are the routine notes that any network of volunteer-run stations needs, published so that operators can act on them. Each note states what was measured, what it means for the data and the remedy:

- **Software update available**: OGN receiver software older than 0.3.0. On 15 October 2026, among the stations that report a position in Europe, 52 of 2,450 ran a release older than 0.3.0, against 1,832 on 0.3.2 and 422 on 0.3.3 (the first measurement, 51 of 2,599, counted the stations outside Europe and the PilotAware ones too).
- **Clock offset above 100 ms** (median of the day), or no NTP figure: the station stamps packets by its own clock. A receiver whose clock is not synchronised reports 16,000 ms; the card shows that as "not synchronised", since the real offset is then unknown. On 15 October 2026 the median station was at 0.6 ms and nine in ten under 4.7 ms, so 100 ms is twenty times the tail and still a tenth of a second, in which a glider at 100 km/h moves under 3 m, so no figure here moves.
- **CPU temperature at 80 °C or above** (median of the day), where a Raspberry Pi starts to slow itself down and the decoder may fall behind. The median station was at 51.5 °C, nine in ten under 66.6 °C.
- **Radio noise above 10 dB** over the reference (median of the day), which reduces the distance at which weak signals are received. Typical sources are a transmitter nearby, a preamplifier or filter to check, or interference from the station's own computer. The median was +3.4 dB, nine in ten under +7.0 dB. To be checked against more days.
- **Reported position changes during the day**, **Configured altitude differs from the terrain**, **Some packets forwarded more than 60 s late**, **Aircraft categories that differ from the usual one** and **Geoid conversion to check** are the five receiver checks of 10.4 (moved, altitude, late, stray categories, altitude offset), with their thresholds.
- **Clock fault** (from 26 October 2026): an hour with at least 100 fixes, more than 30% of which arrived out of time because of its clock (section 1, Station clock fault).
- **Garbage positions** (from 26 October 2026): addresses whose positions from this station the other stations contradicted, and whose fixes from this station were dropped for the day (section 1, Garbage position streams).

The software, clock, temperature and noise notes apply to stations running the OGN receiver software, the only one whose status beacon carries those figures (`CPU:` in the beacon). Software of other makers, such as GXAirCom, is judged by the receiver checks alone. A note gives the figure measured, the threshold, what it means for the data and a link to the remedy in the OGN documentation; for the altitude offset, the rule of the OGN protocol that `A=` is height above the geoid. The notes make no claim about what other stations or the monitor compensate for, which has not been measured.

The signal estimate at 10 km is shown and opens no note: it is the station's own figure, averaged over whatever aircraft happen to fly near it. On 15 October 2026 its rank correlation with the comparison below was 0.76.

**Sensitivity against the neighbouring stations** (from 17 October 2026).
Two stations that hear the same packet can be compared directly. For every FLARM fix
received by two or more stations, each reception's signal-to-noise ratio is
scaled to 10 km by adding k·log10(d / 10 km), where d is the distance from
the station to the aircraft. Free space would give k = 20 (6 dB for each
doubling of the distance), but the signal the receivers report falls more
slowly: on 15 October 2026, within pairs of stations hearing the same fix,
the fitted slope was 0.72 of free space (0.75 within 30 km, 0.67 beyond),
probably because weak packets are not decoded at all and strong ones
compress. With k = 20 a station that hears aircraft farther away than its
partners would be flattered by a few dB. So k is fitted each night as the
within-pair slope over the shared fixes of the pairs that share at least 20,
and published beside the figures; with fewer than 10,000 such receptions in
the day there is no k and no station is judged. Receptions closer than 2 km or farther than 100 km are left out, the
first because the antenna pattern and the aircraft's own attitude dominate
so close, the second because only the strongest packets survive that far
and would flatter the station. For each pair of stations, the difference of
their scaled signals is taken over the fixes they share; a station's
relative sensitivity is the median, one vote per partner, of those
differences, against the partners whose own relative sensitivity is within
6 dB of the network, so that one deaf neighbour does not make its partners
look loud. A partner counts with at least 20 shared fixes, and a station needs at
least 3 partners and 200 shared fixes in all to be judged. A station whose
reported position moved by more than 2 km during the day sits out the
comparison that day, since its distances are measured from its first
position.

A ridge between the station and part of the sky makes it look deaf to the
aircraft behind the ridge, which is a property of the site. The figure is therefore given with
the share of partners against which the station is more than 3 dB low, so that a station
deaf against everyone (equipment) reads differently from one deaf against
partners on one side (terrain). The card says "lower than nearly all its
neighbours" when that share is 80% or more, and "lower than some" below it.

A maintenance note when the relative sensitivity is more than **10 dB**
below the network, a tenth of the signal power. On 15 October 2026 the
fitted k was 14.5, 719 stations were judged (median 11 partners), the
middle half lay between -2.6 and +2.7 dB, nine in ten above -7.7 dB, and
17 stations were below -10 dB; all of these were low against every
partner, which points to the
installation more than to a ridge. In a first measurement of the same day split into two halves, a
station's figure moved by a median of 1.5 dB (90% within 3.9 dB, rank
correlation 0.88), so 10 dB is not crossed by chance. Shown as "Signal
below the neighbouring stations by N dB", with the probable causes in
order: cable loss or a connector, an antenna that is detuned, damaged or
badly placed, no preamplifier where the neighbours have one, local noise.

The page gives each station a card with its last 30 days, found by name, and for regulators a summary per day: the stations judged, the share with no open note, and the share of the radio packets forwarded that came through a station with an open note, which says more than the count of stations, since a station hearing three aircraft a day matters little. Stations are judged on the day when they send beacons and either report a position or forward a radio packet of an aircraft, in Europe until 24 October 2026 and anywhere in the world from 25 October; on 15 October 2026 that was 2,450 stations. Availability is left empty on a day with hours missing from the recording.

How many stations there are (from 25 October 2026) is counted over the last 30 days of these rows: every name with a row, that is every station that sent beacons on at least one day, and how many of them forwarded at least one radio packet of an aircraft on any day of the window, overall, per kind and per country and region. A name is counted once, under the kind of its last day. Country and region come from the station's last reported position and the Natural Earth admin-1 boundaries at 1:10 million (public domain), simplified to 0.002 degrees, about 200 m, by `tools/admin1/build_admin1.py`, which gave the same country and region as the full boundaries for all 2,839 stations of 11 to 23 October 2026; near a border the boundaries themselves can be a few hundred metres off. The region is the first administrative level, except Italy, France, Spain and Slovenia, whose provinces, departments and municipalities are grouped into their regions, and the United Kingdom, split into its four nations. A point just off a simplified coast is moved up to about 5 km to find land; one left at sea has no country. The map of the page shows the stations with a position heard in the last 1, 7 or 30 days, by whether they forwarded an aircraft in those days.

**Where a new station would help most** (from 17 October 2026). The map of
section 2 gives, per 0.25-degree cell, the time each aircraft spent without
radio signal. Two effects have to be taken out before it shows where
stations are missing. A paraglider pilot's body shields the radio for part of every circle
(section 7), so free flight loses signal even under good coverage; and a cell
where nobody flies has no silence to count, however few stations it has.

So the silence is measured on the aircraft whose losses come mostly from
coverage, and applied to the flying of their own family. For free flight the
probe is the paragliders and hang gliders sending two or more radio systems
under one address that day; for gliders it is the gliders themselves, whose
antennas sit in the fin with no pilot around them. On 15 October 2026 the
probe for free flight was without signal for 30% of its airborne time,
against 54% for the free-flight aircraft sending one system, and gliders
for 23%. The two families are kept apart because they rarely share a cell:
that day only 12 cells held an hour of each, and there the two shares did
not rank the cells alike (rank correlation close to zero), partly because
three quarters of the free flight was within 300 m of the ground and two
thirds of the gliding above it.

For each cell, family and band of height above the ground (0-300,
300-600, 600-1,200 and above 1,200 m), the nightly run stores the probe's
airborne time, the part of it without signal, the number of probe aircraft,
and the airborne time of the whole family whatever it carries. The page adds
up the last 28 days. A cell's **lost time** is, summed over families and
bands, the family's airborne time times its probe's share without signal at
the same band: the hours of flying that a network hearing that cell as well
as it hears the probe elsewhere would have made visible. A band counts only
with at least 2 hours of probe time from at least 5 probe aircraft-days, so
that one pilot with a badly placed tracker does not paint a cell. The map
shows, for each cell, the lost time, the lowest band where the probe is heard
at least 80% of the time (how low the network reaches there), read on the
families whose probe passes the floors in that band and given only when every
counting band above it is heard as well (the popup says when the bands below
it were too thin to measure), and the stations of the latest day within 30 km
of the cell's centre, with a PilotAware twin at the same spot shown as one.
A station that sends its own beacon but forwarded no aircraft in the last
30 days is listed apart, as heard but forwarding nothing, and is left out of
the count: it adds nothing to coverage, and listed among the receivers it made
the Grappa cell look served by two FANET bases 11 km away (27 October 2026).

On 15 October 2026 alone, with those floors applied to one day, 41 cells had
a band that counted, and they lost 173 hours. One cell, on the south side of
the Grappa massif, lost 92 of those hours, flown by 79 probe aircraft,
almost all of it free flight below 300 m, which is the low flying near the
slopes and the landing fields that a station on the site itself would hear.

Two choices the rule above leaves open. The probe's "time" is the radio time judged
(the same segments as the visibility measure of section 2), and flying of unknown height
above the ground is left out of every band.

What it cannot see: flying that no network hears at all, by radio or app,
leaves no track; a cell where the probe never flies is left blank, even with
plenty of flying of one-radio aircraft; and the best site within a cell, a
ridge or a hut with a view, is for the club to find, with the lowest band
heard as the guide.

**What only this station delivers** (from 2 November 2026, table
`daily_station_unique`). For each station and day, the nightly counts the
flying the station delivered to OGN and the part of it that no other station
delivered, per band of height above the ground: below 300 m, 300 to 1,000 m,
and 1,000 m and above. A share near 100% says that the aircraft the station
hears would mostly vanish from the network without it; a share near zero says
its neighbours hear the same aircraft. Height decides the answer, because an
aircraft high up is in sight of many stations at once: on 1 November 2026 the
median station delivered alone about 30% of what it heard below 300 m, 10%
between 300 and 1,000 m, and 1.4% above. A station at a landing field and one
on a summit are therefore compared band by band.

The unit is a step: a device address and a 10-second slice of the packets'
own time stamps. A step is delivered by every station that forwarded at least
one packet of that address with a time stamp inside the slice, and is unique
to a station when it was the only one. Steps are counted in hours, 360 to the
hour. Only systems that a station hears over the air count (FLARM, FANET,
ADS-L, the OGN tracker, PilotAware), since a position sent by a phone app has
no station to credit; packets under 5 km/h, of ground vehicles and static
objects, and of unknown ground height are left out, so that aircraft standing
on a landing field next to a station do not count as its flying. The band of a
step is taken from its first packet to arrive. A copy of a packet is accepted
up to 5 minutes after its time stamp, the same limit as everywhere else
(section 1); later copies, and time stamps ahead of their arrival, are
dropped.

The card adds up the last 30 days and ranks the station's share, in each band,
among the stations with at least one hour heard in that band over the same
days, a tie counting half. A device that sends a position only every 20 to 30
seconds, as most FANET devices do, fills one step in two or three: its flying
is undercounted the same way in both figures, so the share stays fair while
the hours read low.

What it cannot see: a station that hears an aircraft only when another station
hears it too may still matter on the day the other one fails, which this
measure leaves to availability; two receivers under the same name count as
one; and the hours are flying heard, so a station in a place where nobody flies
shows little whatever its reach.

### 10.6 Devices by country and region

From 25 October 2026 the nightly batch notes, for each device, the countries
and regions where it flew that day. A device is a source's address: the same
FLARM, FANET or app address on one system. It counts in a region when at
least one of its positions there is airborne by the speed of section 1
("Airborne"), at the day's majority category of its system. Positions on the
ground, rotating random addresses, devices that asked not to be tracked and
fixes the measures set aside are left out. Country and region come from the
Natural Earth admin-1 boundaries of section 10.5, looked up once per cell of
0.01 degree, about a kilometre, so a position within a kilometre of a border
can fall on the wrong side. A position at sea has no country and is not
counted.

The addresses are kept for the current and the previous month (section 9).
At the end of that time the month is reduced to distinct devices per
country, region, source and category, and the addresses are deleted. Each
level is counted on its own: a country's figure is the number of distinct
devices that flew anywhere in it, never the sum of its regions, since a flight
from the Grappa to Trentino puts one device in both Veneto and Trentino-Alto
Adige and still counts it once for Italy. In the same way the figure for all
sources counts once a device heard on two systems. A device's category for
the month is the lowest category number it had on the system, the rule of
the monthly device counts.

The published figures are also split by the aircraft category each device
declared (from 26 October 2026): the category its configuration sets, so a unit
moved between aircraft and never reconfigured keeps its old kind, and the
lowest category number of the month when it declared several.

ADS-B is stored like every other source but left out of the all-sources
figure and not published (26 October 2026): the network's receivers hear it
mostly from airliners, 1,679 of Germany's 1,854 devices on the first day, and
the figures are about the uncertified systems light aviation carries. A way to
tell the light aircraft among them apart would bring its row back.

A device is not a pilot: one pilot can carry a FLARM and a phone app, and an
aircraft lends its device to several pilots. The counts follow the receiver
coverage as much as the flying, since a valley without a station, or with a
station down for a week, shows no radio device there however many fly. Small
counts are published as they are, down to one device: the OGN feed itself
publishes every position live to anyone, so a monthly count of a region
says less about a pilot than its source does.

### 10.7 Station reception rose

From 25 October 2026 each station has a rose: where around it the aircraft it
hears are, and how far. For every station and every source (the tocall, as in
section 7), the nightly counts the direct airborne radio receptions in 36
sectors of 10 degrees by bearing from the station to the aircraft, north up
and clockwise. A reception is direct when the station is the last one named
in the packet's path; airborne is the speed test of section 1 on the packet's
own category, the same as the device pattern of section 7. Fixes the measures
set aside as implausible, fixes in a window excluded from the feed, and
receptions more than 1,000 km away (a wrong position) are left out. The
station's position is its first `&` beacon of the day inside the recorded
area, as in section 10.5.

Per sector the batch keeps the number of receptions by distance, in 16 bins
(under 2 km, then 2 km times 1.5 for each step, the last one open from 584
km), and the sum of the signal scaled to 10 km as in section 7
(`snr + 14.4 * log10(km / 10)`), for receptions from 2 km out. No single
distance and no address is kept. A station and source with no reception in a
day get no row. Addresses that send garbage positions, jumping hundreds of km
every few seconds at a flat signal, are left out by name until a general rule
exists: FLR18008D, heard only by Stallikon. From 26 October 2026 the nightly
writes the table itself, in a family of its own (`station_rose`) so that a
failure in the rose costs the other tables nothing, and deletes the days older
than 30 before the run's day; `tools/station_rose_backfill.py` is kept for
gaps, and for the days recorded before that date. A reception heard before
its station's first beacon of the day is held until the beacon comes. The
nightly takes the reception before the vote of categories and before the
per-stream drop, as the backfill does, but after the DDB's no-track list,
which the backfill ignores. The page adds the last 30 days recorded and shows, per
sector, the 95th-percentile reach, read from the histogram by interpolating
in the logarithm of the distance, and the mean signal at 10 km. A sector
with fewer than 20 receptions (20 with a signal, for the mean) shows no
figure.

Read the two together. A short reach with a normal signal at 10 km is
terrain: a ridge or a building masks the sector, and the signal that does
arrive is as strong as anywhere. A low signal at 10 km, in one sector or in
all, is the antenna or something next to it (a metal roof, a cable, a
mast). The reach also follows the traffic: a sector over the sea or a
valley with no flying shows a short reach however good the station is, so a
reach is a lower bound of what the station can hear. The first rose was
filled from the 7 days of recording left on 25 October (by the backfill); the
page says how many days it covers.

### 10.8 Maker and firmware of each device

From 27 October 2026 the nightly batch notes, for each FANET, FLARM and
ADS-L device heard that day, who made it and which FLARM firmware it last
sent. A device is a source's address, as in 10.6, and it counts when it
sent a position that day, airborne or not; rotating random addresses and
devices that asked not to be tracked are left out.

The maker is the first byte of a FANET address, which the FANET
specification (protocol.txt of the fanet-stm32 project, "Manufacturer IDs")
assigns to makers: 0x11 FANET+ (the Skytraxx, Naviter and Skybean
instruments), 0x06 and 0xBA Burnair, 0x20 XC Tracer, 0x08 GXAircom, and so
on. An instrument often sends FLARM, FANET and ADS-L under one address, so
the maker a device's FANET address names is also given to its FLARM and
ADS-L rows, when the same address sent FANET the same day. On 25 October
that reached 174 of 2,033 FLARM devices and 50 of 103 ADS-L devices, with
no collision of two instruments at different places under one address. A
FLARM or ADS-L device that never sends FANET has no maker, so the
maker figures of those systems are lower bounds. Byte 0x0A is FLARM's own
and may sit on any plain FLARM address, so it names no maker and counts as
unknown, with the unregistered bytes (0xFC, 0xFD) and those the registry
does not list. FLARM's `hXX` hardware code has no public table: it is kept
and never turned into a maker.
FANET weather stations and ground stations are not devices here: their
positions are set aside as in 10.5, and they are the bulk of the makers that
make base stations. On 25 October, of the 79 Burnair and 34 GXAircom FANET
addresses heard in Europe sent weather reports, and none sent an aircraft position.

The firmware is the `sX.YY` of the device's last FLARM packet of the day,
which about a third of FLARM devices send; a device that sends none has none
and is not counted in the firmware figures. From 7.40 (19 December 2024 for
PowerFLARM and Classic, 28 April 2025 for Atom) FLARM firmware no longer
expires, while earlier versions stopped working at a set date, so the figure
that matters is how many devices are on 7.40 or later. No version is called
current: the latest differs by device line (7.44 of 9 June 2026 for
PowerFLARM, Atom and Aurora, 7.43 of 6 February 2026 for Classic FLARM) and
changes over time. From 27 October 2026 the spread is also given per FLARM
hardware code (`hXX`, the one sent with the device's latest firmware), which
has no public table: a group is shown by its code, and a group with devices
on a version published only for one line belongs to that line, an inference
the page states as such. Each group also shows the aircraft it flies in, by the lowest
category each of its devices declared in the month, as in the monthly device
counts: a measured figure, with the caveat that a device reports what it was
configured as.

The addresses are kept for the current and the previous month (section 9).
At the end of that time the month is reduced to distinct devices per source,
maker and firmware, and the addresses are deleted. A device is counted once
per source and month under the one maker it was given on any day and the
firmware of the last day it sent one, so each source's rows add up to its
devices whichever way they are summed. Source '' ("All systems") counts a device once across
FANET, FLARM and ADS-L by its bare six-digit address, with the maker any of them gave. A month's makers and the uptake of
a firmware can be followed over time. A device with two prefixes on one
system (a FLARM address also heard as an ICAO one) counts once. The counts
follow the receiver coverage as in 10.6, and a maker's count is a count of
devices on the air, which says nothing about how many of its instruments are
sold.

### 10.9 Coverage in detail: reception by distance, the estimate, and the measured volume

The page conspicuity.eu/stations/coverage/area/ answers, for one square of up
to 40 km and one kind of aircraft, how much of the time an aircraft flying
there goes unheard by radio or by phone app. Where the monitor has measured
it, the page shows the measurement; elsewhere, for radio only, an estimate.
Everything below was measured on the recording of 6 to 29 October 2026, which
holds about 66,600 hours of flying heard by radio (12,938 of free flight,
53,636 of gliders and powered aircraft) and 12,800 by phone app, with the
scripts in `tools/coverage/`.

**Reception by distance.** For every minute in which at least one station
received an airborne aircraft, each other OGN station within 100 km that
forwarded at least one aircraft that day is a candidate, and it either
received that aircraft in that minute or did not (3.3 million aircraft-minutes,
103 million pairs). A pair counts only with a line of sight between the
aircraft and the station's antenna, taken 10 m above the ground, over the
ETOPO 2022 surface at 15 arc-seconds on an earth of 4/3 its radius, sampled
every 250 m within 5 km of either end and every 500 m between. The share of
pairs that received, by distance:

| Distance, km | 0-2 | 2-5 | 5-10 | 10-15 | 15-20 | 20-30 | 30-40 | 40-50 | 50-75 | 75-100 |
|---|---|---|---|---|---|---|---|---|---|---|
| Paraglider or hang glider, FLARM | .93 | .94 | .77 | .59 | .46 | .45 | .25 | .13 | .07 | .03 |
| Paraglider or hang glider, FANET | .74 | .86 | .68 | .42 | .38 | .33 | .20 | .12 | .07 | .03 |
| Glider, FLARM | .96 | .89 | .70 | .52 | .40 | .28 | .18 | .11 | .06 | .02 |
| Powered, FLARM | .95 | .84 | .69 | .55 | .43 | .31 | .22 | .14 | .07 | .03 |

The same figures as curves, each point at the middle of its band:

![Four curves falling with distance: about nine minutes in ten within 5 km for FLARM, about half at 15 km, a quarter or less beyond 30 km, and under one in ten beyond 50 km. FANET starts lower, at 74% within 2 km.](img/reception-distance.svg)

The intervals, from resampling whole days, are within about .02 for gliders
and powered aircraft and wider for free flight (.88 to .97 for FLARM at 0-2
km). FANET ground stations are left out of the candidates: near the flying
sites many of them receive poorly, FANET at 0-2 km in 29% of the minutes
against 75% for OGN stations at the same distance, and counting them
lowered the curve of the stations the estimate actually uses. Two gateways that
forward a remote network from a fixed point (SKTmqtt, SKXFWD) are left out
too. Without the line-of-sight condition the curves fall much faster (50%
reached at 8.5 km for free flight instead of 11.5 km), because stations
hidden by the relief count as misses.

**The estimate.** At each point of the square, at the chosen height above
the ground, the estimate of the time without signal is the product, over the
40 nearest OGN stations within 100 km that have a line of sight to the point,
of one minus the station's share at that distance, read from the curve of the
chosen device and interpolated in the logarithm of the distance. A point that
no station sees is at 100%. No calibration is applied. A single scale fitted
to the measurements was tried and dropped: it capped every point at the
scale itself, 46%, so a point nobody receives could never show as poorly
covered. Maps that keep 0 and 100% in place fitted no better. The top of the
scale cannot be fitted at all, since a cell that no station hears has no
measurement.

**How good the estimate is.** Against the 340 free-flight cell-bands of the
coverage map (section 10.5, 11 to 28 October 2026), the estimate ranks the
cells with a rank correlation of .45 and is pessimistic by 15 points on
average. The measurements themselves, split by day into two halves, agree
with each other at .86, so the estimate misses something real. Correcting
each station by its signal at 10 km, or each 10-degree sector by the
reception rose (section 10.7), did not improve it (.42 and .45). Weighting
each cell by where the probes actually flew raised the rank correlation to .51,
and adding each station's share of the flying hours in which it was alive to
.54, with the bias near zero; the first needs flying already measured, so
the page does not use it. Against the measured volume (below), the estimate
ranks the voxels at .48 for free flight and .55 for gliders and powered
aircraft. For gliders and powered aircraft it ranks as well at 2,000 m above
the ground as near it and is about 10 points optimistic at every height;
above 2,000 m it still gets the level within about 10 points but no longer
which voxels are worse (rank correlation .1 to .2, where the measurements
agree with themselves at .8 to .9). For paragliders, measured up to 2,000 m
above the ground, it ranks as well aloft as low down and grows more
optimistic with height, about 16 points at 1,200 to 2,000 m. The two
references disagree in sign, pessimistic against the cells and optimistic
against the voxels: the cells use only probes carrying two radio systems and
put each gap where the aircraft was last heard, while the voxels use every
aircraft and spread each gap along its path. Which of the two the estimate
should follow is open.

**The measured volume.** Space is cut into voxels in absolute terms: cells of
0.02 degrees and bands of 100 m above sea level, and a coarser level of 0.05
degrees and 250 m. Two channels are kept apart. Radio is every reception by a
ground station, including FLARM and FANET forwarded by internet gateways.
Phone app is SafeSky and Naviter at their own cadences (section 5), Vololibero,
Microtrak at 20 s and flyxc at 60 s; apps without a regular cadence are left
out, since their gaps cannot be told from their rhythm. Each family is kept
apart too: free flight, and gliders with powered aircraft. Every segment
between two fixes of an airborne aircraft is spread over the voxels along the
straight line between them, in proportion to the time spent in each, and so
is its part without signal (the time beyond the source's interval plus 10 s,
as in section 2). A voxel is shown when it holds at least three
aircraft-days and ten minutes of flying; the page uses the fine level where it
passes, else the coarse one, else the estimate. Over Europe the 24 days
held 12,938 hours of free flight and 53,636 of gliders and powered aircraft
by radio, 33% and 20% of them without signal, and 3,015 and 9,819 hours by
phone app, 6% and 9% without signal. Since 30 October 2026 the volume is
computed each night after the main nightly (`volume.py`, run by
`volume-nightly.sh`): one compressed file per day, kept 13 months, monthly
totals kept for good, and the page's tiles rebuilt from the last 12 months and
switched in at once, so a reader never sees half a rebuild. The days start on
6 October 2026. Each run leaves a row in `volume_runs`.

**Phone apps: no estimate yet.** Several models from cell sites were tried,
on OpenCelliD's sites for Italy, Switzerland, Austria, Slovenia and France
(CC BY-SA 4.0) clustered into masts, against 2,800 hours of app flying in the
Alps: features of the nearest site and the number of sites in sight within
10 km (the best: a minute with and without signal told apart 66% of the time);
the product over all sites by distance and elevation angle (55 to 59%); the
nearest site seen within an angle range, the best being 5 degrees below to 2
above the antenna (60%), with or without a very near site as a fallback; and
each Italian operator's sites alone (differences under the noise). The
number of sites in line of sight carries more than the count of all sites
around, and crewed aircraft lose more when the nearest site is seen from more
than about 30 degrees above. The aircraft matters far more than the sites:
an aircraft-day's own share of minutes without signal in one half of the day
foretells the other half 72 to 78% of the time, and a third of the variation
in free flight, a quarter in crewed flight, lies between aircraft-days. The
app alone tells almost nothing (51%). The cause is not identified; the
airframe alone does not explain it, since at the same distance and height
gliders lose 13.8% against 8.0% for powered aircraft, and powered aircraft
4.6% against 6.5% for paragliders. The measured phone volume therefore
describes mainly what the pilots who flew there experienced, with their own
phones and installations, and the floor of three
aircraft-days matters more for it than for radio. A map of the network itself
would compare each aircraft with its own average of the day; it needs more
flying than late October gives.

## 11. Known limits

- A device never heard at all does not appear, and a pilot who carries
  nothing is invisible to this measure as to everyone else.
- Radio counts stop where OGN receivers stop, and app counts include only the
  users who share their position and the apps that forward to OGN at all;
  neither is the number of pilots.
- Receiver coverage and mobile coverage are not spread the same way, so a
  comparison between radio and internet across different populations mixes
  the channel with the place and the pilot. The cleanest comparisons are the
  same device on both channels, the same pilot carrying two systems, and the
  same radio system on different aircraft.
- Random addresses, which change at power-up or every few seconds, can
  count one device several times; they are shown apart in the device
  counts, and in the nightly measures FLARM's are joined back only as far
  as reception is unbroken (section 1).
- Positions are only as good as the fix that produced them.
- One aircraft is one 24-bit address, while Naviter's ids are unique only
  within Naviter: two Naviter users could in principle share an address with
  each other or with a radio device.
- The systems of one address may declare different categories; the live
  measures take the category of the packet they are counting, and the
  nightly measures the address's majority category (section 10).
- A restart of the service loses the totals not yet written (at most 15
  minutes) and every silence that spans it; nothing is counted twice, and no
  silence is invented.
- The altitude reference of drones on the feed is not documented. The Remote
  ID standards carry a height above the WGS84 ellipsoid, which in Europe lies
  40 to 55 m below sea level; if that is what arrives, a drone looks that
  much higher than it is, which moves it across the 50 m band of section
  10.1 and makes the vertical margin of an encounter smaller in effect.
- The live service still files a crewed aircraft declared as a drone under
  drones in the monthly flying time (section 1, `monthly_hours`); only the
  nightly measures of section 10 set it aside.
- A declared drone heard by no ADS-B and with no database entry is
  classed by how it flies (10.1, from 9 October 2026), which gives a
  probable identity and leaves its declaration standing: a fixed-wing drone and a light aircraft
  fly alike, a paraglider's instrument set to drone and soaring in a strong
  wind can hover like a multirotor, and the classes count address-days, so one
  device can fall in two classes on two days.
- The limits of section 1 catch only what no aircraft of the kind can do.
  A wrong fix within them, a paraglider placed 1 km off its track or an
  altitude 300 m too high, passes as flight. They rest on the declared
  category, so an aircraft declaring the wrong one is judged by its limits:
  a jet set up as a glider loses everything above 400 km/h.
- FLARM's 0 is replaced only for paragliders and hang gliders, the only
  kinds where it was measured. The live service applies the replacement and
  the limits from the deploy of 9 October 2026 on; the days before keep the
  figures they had, except those recomputed from the raw recording, which
  covered seven days until 24 October 2026 and covers 30 since. The whole-day verdict on a stream needs the whole day,
  so only the nightly measures apply it, and the live flying time keeps the
  possible fixes of such a stream.
- The nightly measures need the raw recording: a day the service was stopped
  for has its missing hours missing for good.

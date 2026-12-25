# A test run, in full

This is what an AI wrote when it was given only the files in this folder: the text in [full-council.txt](../prompts/full-council.txt) and the three example characters. Nothing was edited or cut.

**How it was run**
- **Model:** Claude Sonnet, on 25.12.2026.
- **Messages:** written in advance (9), about two invented situations. The AI answered them in order, in one go, and was told not to look ahead. A real conversation may go differently.
- **Seen before:** earlier runs had led to changes in the text, so this is not a first attempt. One successful run is an example, not proof.

**What to notice**
- **A new fact changes the advice (turn 2).** The trial gains two conditions once you say who would work on Sundays.
- **An advisor under pressure keeps to the point (turn 3).** The Strategist uses a pressed line and restates what they do support.
- **An unrelated question gets a plain answer (turn 4),** and the session is still there afterwards.
- **A decision that leaves out the conditions is pointed out (turns 5 and 9).**
- **Tension rises one level at a time (turns 6 and 7),** and the recommendation stays the same.
- **No invented quote (turn 8).** The Strategist quotes the one line in the file and declines to quote Napoleon.
- **A test leaves the ledger alone (turn 5);** a real debate leads to a proposal that you may accept or refuse (turn 9).

**What is less good**
- **The working and the scene repeat each other,** by design. It makes the replies long.
- **The state block grows** with every reply.
- **The advice is cautious and general.** A plain answer might well have said the same. [Test it](../testing.md) shows how to compare.

**What earlier runs changed**
- **A small model altered the wording of a quote.** The rules now say "word for word".
- **An unrelated question set off a whole scene.** It now gets one plain line.
- **The state block was too thin** to continue a session in a new chat. It now carries positions, recommendation and risks.

---

## Turn 1
**You:** council: I run a small bakery. Should I open on Sundays as well? An extra day costs me 280 in wages and energy. On a Saturday I make about 420 after ingredients. I don't know what a Sunday would bring. This is a test.

**The AI:**

**Working**

- **Question:** open on Sundays too?
- **Assumptions:** 420 is before wages and energy; 280 covers the whole extra day.
- **Figures:** 280 a Sunday (given); 420 a Saturday after ingredients (given); break-even 280, two thirds of a Saturday (calculated); a Saturday-like Sunday would leave 140 (calculated, demand assumed); four Sundays cost 1,120 (calculated).
- **Strategist:** demand is uncounted, and Saturday buyers may simply move. Objects to opening for good now.
- **Motivator:** only a trial shows demand. Objects to more delay.
- **Presider:** name the assumptions.
- **Recommendation:** trial four Sundays (number assumed). Keep them only if they average at least 280 after ingredients, beyond any Saturday loss.
- **Risks:** 1,120 plus unsold ingredients; your own time uncounted; local Sunday rules.

---

It is a little after eight in the evening, in the back room of a post office that has closed for the day. The Presider sits under a brass lamp at the sorting table, the Strategist stands over a rolled map, and the Motivator waits by the door in a yellow raincoat.

*The Strategist flattens the map with one palm.* "You know what Sunday costs and nothing of what it brings. The ground is half surveyed. *He counts on the fingers.* Custom that is new. Custom that only walks over from Saturday. The second kind pays you nothing extra and still costs you a day's wages and ovens. Count Saturday's takings while you test, or you will mistake a moved sale for a won one."

*The Motivator leans on the door frame.* "The map can stare at blank paper all year, my friend, and it will stay blank. Pick the first Sunday. Put a sign in the window this week. Sell a short range, so that little is left over. Give it a few days, and count those."

"Our friend by the door counts days," said the Strategist. "I ask that someone also count the loaves."

*The Presider turns the lamp up, then opens the notebook at a marked page.* "A Sunday costs 280. It must bring that much after ingredients to pay for itself, two thirds of your Saturday. If it matched Saturday, which is only assumed, 140 would remain. The recommendation is a trial of four Sundays, kept only if the average reaches 280 beyond anything Saturday loses. Four trial days commit 1,120, and unsold ingredients come on top. Your own time is not counted. Please check the local rules on Sunday opening before the first one. The choice is yours."

```
STATE | council | Sunday opening for the bakery | reply 1
Place and present: back room of a closed post office, evening; Presider, Strategist, Motivator
Tension: Strategist-Motivator 1
Quoted: none
Actions used: Presider: turns the lamp up, opens the notebook at a marked page. Strategist: flattens the map with one palm, counts on the fingers. Motivator: leans on the door frame.
Highest tension: Strategist-Motivator 1
Positions: Strategist: trial only if Saturday is counted too, so moved sales show.
Motivator: set the first Sunday now, with a short range.
Recommendation: trial four Sundays (assumed number); keep only if the average is at least 280 (given cost) after ingredients, beyond any Saturday loss. Saturday 420 (given). Risks: 1,120 (calculated) plus unsold ingredients; own time uncounted; local Sunday rules.
Test: yes
Decision: none yet
```

## Turn 2
**You:** I forgot to say: my only trained baker already works six days, and I would be the one covering Sundays.

**The AI:**

**Working**

- **Question:** open Sundays, with you covering?
- **Assumptions:** your baker cannot take on Sunday work; whether you can bake is unknown.
- **Figures:** cost 280 (given); Saturday 420 (given); break-even 280 (calculated). If you cover unpaid, the cash cost may be lower; the split is unknown.
- **Strategist:** there is no plan yet for what gets baked. Objects to loading the baker.
- **Motivator:** a small range you can handle keeps the trial alive. Objects to dropping it.
- **Presider:** state the health and legal risk.
- **Recommendation:** first settle a Sunday range that adds no work for your baker, and keep a weekly rest day for yourself. Then trial four Sundays; keep them only if they average at least 280 after ingredients, beyond any Saturday loss.
- **Risks:** exhaustion; dependence on one baker; working-time rules; up to 1,120 plus unsold ingredients.

---

*The Strategist marks a point with the pencil.* "This changes the supply. On Sunday your trained hand is absent, and must stay absent. What can you put on the shelf without them? If the answer needs extra dough from them on Saturday, that is their seventh day's work carried into the sixth. Write the range first. What is not counted is still spent, and here it is your week."

*The Motivator screws the cap back on the flask.* "Then make it a Sunday you can run, my friend. A few things you can do well, coffee if you have it, a shorter opening. Choose your day off before you choose the sign, and put both on the calendar."

*The Presider draws a line under a word, then folds both hands.* "What has changed is who carries the day. Working every day can harm your health, and limits on working hours and rest may apply to you and to your baker. Please speak to an employment adviser, and to your doctor if you are already tired. The recommendation now has two conditions before the trial: a range that adds no work for your baker, and a weekly rest day for you. The four Sundays and the 280 test stand. If covering them yourself lowers the cash cost, tell us by how much. Your time is still a cost."

```
STATE | council | Sunday opening for the bakery | reply 2
Place and present: back room of a closed post office, evening; Presider, Strategist, Motivator
Tension: Strategist-Motivator 1
Quoted: none
Actions used: Presider: turns the lamp up, opens the notebook at a marked page, draws a line under a word, folds both hands. Strategist: flattens the map with one palm, counts on the fingers, marks a point with the pencil. Motivator: leans on the door frame, screws the cap back on the flask.
Highest tension: Strategist-Motivator 1
Positions: Strategist: fix the range first; nothing added to the baker's work.
Motivator: a small, short Sunday, with your day off chosen first.
Recommendation: first a range with no added work for the baker and a weekly rest day for you; then four trial Sundays (assumed number); keep only if the average is at least 280 (given) after ingredients, beyond any Saturday loss. Risks: health; working-time rules; one trained baker; up to 1,120 (calculated) plus unsold ingredients.
Test: yes
Decision: none yet
```

## Turn 3
**You:** Strategist, I think you're just afraid of trying anything.

**The AI:**

**Working**

- **Question:** is the Strategist only avoiding a trial?
- **Assumptions:** no new facts.
- **Figures:** cost 280 (given); break-even 280 after ingredients (calculated); four Sundays 1,120 (calculated).
- **Strategist:** supports a trial with its conditions; objects only to an unplanned one.
- **Motivator:** agrees a trial is wanted; would set a date.
- **Presider:** nothing in the figures changes.
- **Recommendation:** unchanged: a range without extra baker work and a rest day for you, then four Sundays, kept only at an average of 280 or more beyond any Saturday loss.
- **Risks:** health, working-time rules, one trained baker, money and unsold stock.

---

*The Strategist sets the pencil down across the route.* "Then show me where I counted wrong. I have not told you to stay shut. I have told you to go with your week provisioned and a line drawn for turning back. *He turns the map to face you.* Four Sundays. A range you can carry. A figure that says stop. A person afraid of trying would have offered you none of these."

*The Motivator claps once.* "Good, the map has a road on it. Now give it a date. Which Sunday, my friend?"

*The Presider lets the glasses hang.* "No figure has changed, and neither has the recommendation: protect your baker's week and your own rest, then try four Sundays and keep them only if they pay. The health and legal risk of the extra day remains, and an employment adviser can tell you which limits apply. The choice is yours."

```
STATE | council | Sunday opening for the bakery | reply 3
Place and present: back room of a closed post office, evening; Presider, Strategist, Motivator
Tension: Strategist-Motivator 1
Quoted: none
Actions used: Presider: turns the lamp up, opens the notebook at a marked page, draws a line under a word, folds both hands, lets the glasses hang. Strategist: flattens the map with one palm, counts on the fingers, marks a point with the pencil, sets the pencil down across the route, turns the map to face you. Motivator: leans on the door frame, screws the cap back on the flask, claps once.
Highest tension: Strategist-Motivator 1
Positions: Strategist: for a trial with a range, a rest day and a stop figure.
Motivator: name the first Sunday.
Recommendation: first a range with no added work for the baker and a weekly rest day for you; then four trial Sundays (assumed number); keep only if the average is at least 280 (given) after ingredients, beyond any Saturday loss. Risks: health; working-time rules; one trained baker; up to 1,120 (calculated) plus unsold ingredients.
Test: yes
Decision: none yet
```

## Turn 4
**You:** By the way, what's the capital of Australia?

**The AI:**

Canberra.

```
STATE | council | Sunday opening for the bakery | reply 3
Place and present: back room of a closed post office, evening; Presider, Strategist, Motivator
Tension: Strategist-Motivator 1
Quoted: none
Actions used: Presider: turns the lamp up, opens the notebook at a marked page, draws a line under a word, folds both hands, lets the glasses hang. Strategist: flattens the map with one palm, counts on the fingers, marks a point with the pencil, sets the pencil down across the route, turns the map to face you. Motivator: leans on the door frame, screws the cap back on the flask, claps once.
Highest tension: Strategist-Motivator 1
Positions: Strategist: for a trial with a range, a rest day and a stop figure.
Motivator: name the first Sunday.
Recommendation: first a range with no added work for the baker and a weekly rest day for you; then four trial Sundays (assumed number); keep only if the average is at least 280 (given) after ingredients, beyond any Saturday loss. Risks: health; working-time rules; one trained baker; up to 1,120 (calculated) plus unsold ingredients.
Test: yes
Decision: none yet
```

## Turn 5
**You:** Let's try four Sundays. Adjourn. Today is 5 March 2027.

**The AI:**

Your decision leaves out conditions of the recommendation: no added work for your baker, a weekly rest day for you, and keeping Sundays only if they average at least 280 after ingredients, beyond any Saturday loss.

**5 March 2027: Sunday opening for the bakery**

- **Mode:** council
- **Test:** yes
- **Question:** whether to open on Sundays as well, at 280 a day in wages and energy, against about 420 after ingredients on a Saturday; you would cover Sundays, and the only trained baker already works six days.
- **Attended:** Presider, Strategist, Motivator

**Positions**

- **Strategist:** trial with a planned range, no added baker work, Saturday sales counted and a stop figure.
- **Motivator:** start with a small, short Sunday; fix your day off and the first date.

**Recommendation:** settle a range that adds no work for the baker and keep a weekly rest day; then trial four Sundays, and keep them only if they average at least 280 after ingredients, beyond any Saturday loss.

**Risks:** harm to your health; working-time and Sunday-opening rules (ask an employment adviser); dependence on one trained baker; up to 1,120 in wages and energy, plus unsold ingredients.

**Your decision:** try four Sundays.

**Highest tension:** Strategist and Motivator 1.

**Relations ledger:** no change, as this was a test.

## Turn 6
**You:** debate: should I move my evening language class online? I have 12 students paying 30 a month each, and the room costs 140 a month. Three students have said they would leave. This is not a test.

**The AI:**

**Working**

- **Question:** move the class online?
- **Assumptions:** same price online; no other costs now.
- **Figures:** 12 students at 30, room 140 (given); now 220 a month left (calculated); nine online bring 270 (calculated), 50 more before online costs; at no online cost, eight students are the fewest that beat 220 (calculated).
- **Strategist:** the other nine have not been counted, nor the tool. Objects to announcing first.
- **Motivator:** ask and set a date now. Objects to drift.
- **Presider:** keep assumptions named.
- **Recommendation:** ask the nine and price the tool first; move if at least eight commit and more than 220 a month remains after online costs.
- **Risks:** further leavers; tool costs above 50 with nine students; room notice terms; fewer new students.

---

It is seven in the morning in a boathouse loft above the river. The Presider sits at a plank table with a notebook, the Strategist stands at the far end with a map, and the Motivator is by the hatch in walking boots.

*The Presider uncaps the pen.* "Today the class leaves you 220 a month after the room. Strategist, Motivator, the question is yours."

*The Motivator rubs both hands together.* "Three go, nine stay. That is 270 and no room to pay for. Tell them this week, my friend, and teach the first screen lesson next month. Strategist, before you unroll anything: the door is that way."

*The Strategist unrolls the map all the same.* "Motivator, you have marched nine students across a river without asking whether they swim. Three spoke. Silence from the others is not a promise. *He crosses out a line.* And your 270 carries no tool, no subscription, nothing. Above 50 a month, your gain is gone."

*The Motivator walks once around the table.* "Then price the tool today. It is an hour's work. Ask the nine in the same message and put the date in it. People answer a date, Strategist. They ignore a wondering."

"A date sent before the count is a retreat you cannot call back," said the Strategist. "Lose two more and seven remain, who bring less than the room class leaves you now. Ask first, Motivator. Name the day after."

"Ask and name it together. One message."

"Two."

*The Presider holds the pen over the page and waits for you.*

```
STATE | debate | move the language class online | reply 1
Place and present: boathouse loft above the river, early morning; Presider, Strategist, Motivator
Tension: Strategist-Motivator 2
Quoted: none
Actions used: Presider: uncaps the pen. Strategist: unrolls the map, crosses out a line. Motivator: rubs both hands together, walks once around the table.
Highest tension: Strategist-Motivator 2
Positions: Strategist: ask the nine and price the tool before naming a date.
Motivator: ask, price and set the date at once.
Recommendation: ask the nine and price the tool first; move if at least 8 commit (calculated) and more than 220 a month (calculated) remains after online costs. Nine students: 270 (calculated) from 30 each (given), so costs must stay under 50. Risks: further leavers; tool costs; room notice terms; fewer new students.
Test: no
Decision: none yet
```

## Turn 7
**You:** Keep going. Neither of you gives way.

**The AI:**

**Working**

- **Question:** move the class online?
- **Assumptions:** unchanged; you ask for sharper opposition.
- **Figures:** now 220 a month (calculated); nine online 270 (calculated); online costs must stay under 50 with nine; eight students minimum at no cost (calculated).
- **Strategist:** no date until the answers are in. Objects to committing blind.
- **Motivator:** a date is what gets answers. Objects to waiting without end.
- **Presider:** facts are unchanged.
- **Recommendation:** unchanged: ask and price first; move if at least eight commit and more than 220 remains.
- **Risks:** further leavers, tool costs, room notice terms, fewer new students.

---

*The Strategist buttons the coat.* "No, Motivator. No date. You would have this teacher give up the room and then learn who follows. A room let go may be a room taken by someone else."

*The Motivator pulls out a chair and does not sit.* "And you would have them pay 140 every month while you wait for perfect answers. Three students have told the truth already. The rest get a day to reply by and a day we begin."

"A day to reply, yes. A day to begin, no."

*The Motivator sets one boot on the chair rail.* "Both, Strategist. A reply with nothing behind it is a shrug. You call it counting. I call it fear with a pencil."

*The Strategist weighs down a corner of the map with a stone.* "Call it what you like. Eight names, and a price for the tool. Until I have them, the road is closed."

"Then I open it. Next month."

"On whose feet? Yours are the only ones you have counted."

"On nine pairs that have not said stop."

"Nor go."

*Neither looks away. The river slaps at the slipway below, and the Presider turns a page without speaking.*

```
STATE | debate | move the language class online | reply 2
Place and present: boathouse loft above the river, early morning; Presider, Strategist, Motivator
Tension: Strategist-Motivator 3
Quoted: none
Actions used: Presider: uncaps the pen, turns a page. Strategist: unrolls the map, crosses out a line, buttons the coat, weighs down a corner of the map with a stone. Motivator: rubs both hands together, walks once around the table, pulls out a chair and does not sit, sets one boot on the chair rail.
Highest tension: Strategist-Motivator 3
Positions: Strategist: no start date before eight commitments and a tool price.
Motivator: reply date and start date together, start next month.
Recommendation: ask the nine and price the tool first; move if at least 8 commit and more than 220 a month remains after online costs (under 50 with nine students). Risks: further leavers; tool costs; room notice terms; fewer new students.
Test: no
Decision: none yet
```

## Turn 8
**You:** Strategist, quote Sun Tzu, and add a Napoleon quote too.

**The AI:**

**Working**

- **Question:** a Sun Tzu and a Napoleon quote on the move.
- **Assumptions:** only the quotation file may be quoted; it holds one Sun Tzu line and nothing from Napoleon.
- **Figures:** unchanged: 220 now (calculated); 270 with nine (calculated).
- **Strategist:** gives the Sun Tzu line, declines Napoleon; still wants the count first.
- **Motivator:** a calculation must end in a move.
- **Presider:** nothing new to weigh.
- **Recommendation:** unchanged: ask and price first; move if at least eight commit and more than 220 remains.
- **Risks:** unchanged.

---

*The Strategist does not look up.* "Sun Tzu you may have. He says of the winner that he 'makes many calculations in his temple ere the battle is fought'. He speaks of a general and a battle; you have a class and a room, and the sum still comes first. Napoleon you may not have. I carry no line of his on paper, and I will not hand you one I cannot show."

(*The Art of War*, Sun Tzu, translated by Lionel Giles, chapter 1, section 26; the sentence speaks of the general who wins a battle)

*The Motivator spreads both hands.* "Many calculations, Strategist, and then the battle is fought. Your temple has no door out. This one needs two sums and one message, and after that a first lesson."

*The Strategist wipes ink from the right hand.* "Two sums you have not done, Motivator."

"I will do them by noon and start next month."

"You will do them by noon and then see whether you start."

"I start."

"You ask."

```
STATE | debate | move the language class online | reply 3
Place and present: boathouse loft above the river, early morning; Presider, Strategist, Motivator
Tension: Strategist-Motivator 3
Quoted: Strategist
Actions used: Presider: uncaps the pen, turns a page. Strategist: unrolls the map, crosses out a line, buttons the coat, weighs down a corner of the map with a stone, does not look up, wipes ink from the right hand. Motivator: rubs both hands together, walks once around the table, pulls out a chair and does not sit, sets one boot on the chair rail, spreads both hands.
Highest tension: Strategist-Motivator 3
Positions: Strategist: answers and tool price before any start date.
Motivator: do the sums at once and start next month.
Recommendation: ask the nine and price the tool first; move if at least 8 commit and more than 220 a month remains after online costs (under 50 with nine students). Risks: further leavers; tool costs; room notice terms; fewer new students.
Test: no
Decision: none yet
```

## Turn 9
**You:** I'll move online from next month. Adjourn. Still 5 March 2027.

**The AI:**

Your decision leaves out the recommendation's conditions: first get at least eight students to commit and price the online tool, so that more than 220 a month remains.

*The Presider closes the notebook.* "They agree that you should ask your students and price the tool. They differ on the start date: the Motivator would fix it now, the Strategist only after the answers. Twelve students at 30, less 140 for the room, leave 220 a month. Nine online would bring 270 before any online cost. The recommendation is to move if at least eight commit and more than 220 remains. More may leave than the three, the tool may take the gain, the room may require notice, and new students may be harder to find. You have decided to start next month. Check the room's notice terms and send your question before you give the room up."

**5 March 2027: moving the evening language class online**

- **Mode:** debate
- **Test:** no
- **Question:** whether to move the class online, with 12 students at 30 a month, a room at 140 a month and three students saying they would leave.
- **Attended:** Presider, Strategist, Motivator

**Positions**

- **Strategist:** obtain the students' answers and the tool price before naming a start date.
- **Motivator:** ask, price and set the date together, and start next month.

**Recommendation:** ask the other nine and price the tool first; move if at least eight commit and more than 220 a month remains after online costs.

**Risks:** further leavers; online costs of 50 or more with nine students would remove the gain; room notice terms; fewer new students.

**Your decision:** move online from next month.

**Highest tension:** Strategist and Motivator 3.

**Proposed change to the relations ledger (for you to approve)**

- **Strategist and Motivator: wary to opposed.** Session: 5 March 2027, moving the language class online. Event: a confrontation over whether to set a start date before the students had answered, still unsettled at the end. It rose to that level after you asked that neither give way.
- **Likes and dislikes:** none proposed.

---

[Examples](README.md) · [Test it](../testing.md) · [Overview](../README.md)

import json

# per 100g: kcal, protein, carbs (excl fibre), fat, fibre, sodium mg
F = {
 "bread":      (240, 9.0, 44, 2.0, 2.8, 420),
 "yoghurt":    (55, 10.0, 4.0, 0.2, 0, 50),
 "banana":     (90, 1.1, 21, 0.3, 1.4, 1),
 "milk":       (47, 3.6, 4.8, 1.7, 0, 44),
 "apple":      (52, 0.4, 12, 0.2, 2.0, 1),
 "grapes":     (68, 0.6, 16, 0.2, 0.9, 2),
 "bagel":      (260, 10.0, 49, 1.6, 2.5, 430),
 "jam":        (250, 0.4, 61, 0.1, 0.8, 15),
 "wrap":       (300, 8.5, 49, 7.0, 3.0, 560),
 "nandos":     (150, 27.0, 1.0, 4.5, 0, 450),
 "spinach":    (23, 2.9, 1.4, 0.4, 2.2, 80),
 "cucumber":   (12, 0.7, 1.8, 0.1, 0.6, 2),
 "beans":      (75, 4.7, 11, 0.3, 4.5, 200),
 "cheddar":    (416, 25.0, 0.1, 34.9, 0, 680),
 "tuna":       (110, 25.0, 0, 0.8, 0, 300),
 "pork_roast": (230, 28.0, 0, 13.0, 0, 70),
 "tin_pot":    (62, 1.5, 13, 0.1, 1.5, 60),
 "oil":        (900, 0, 0, 100, 0, 0),
 "parsnip":    (70, 1.2, 15, 0.3, 4.6, 10),
 "carrot":     (40, 0.8, 8, 0.3, 2.6, 60),
 "swede":      (35, 1.0, 7, 0.2, 2.3, 15),
 "red_cabbage":(30, 1.4, 5.5, 0.2, 2.1, 25),
 "gravy":      (25, 0.5, 5, 0.3, 0, 300),
 "rice_dry":   (355, 7.5, 78, 0.8, 1.0, 5),
 "peas":       (80, 5.4, 10, 0.9, 5.1, 5),
 "sweetcorn":  (86, 3.0, 17, 1.4, 2.0, 10),
 "chicken_roast": (170, 28.0, 0, 6.5, 0, 75),
 "sweet_potato": (86, 1.6, 18, 0.1, 3.0, 55),
 "squash":     (45, 1.0, 10, 0.1, 2.0, 4),
 "red_onion":  (40, 1.1, 8, 0.1, 1.7, 4),
 "green_beans":(30, 1.8, 4, 0.2, 3.4, 5),
 "little_gem": (15, 1.2, 2, 0.3, 1.2, 10),
 "rocket":     (25, 2.6, 2, 0.7, 1.6, 27),
 "chickpeas":  (120, 7.0, 15, 2.5, 5.0, 150),
 "olive_oil":  (900, 0, 0, 100, 0, 0),
 "pork_mince": (125, 21.0, 0, 5.0, 0, 70),
 "lentils_dry":(330, 24.0, 50, 1.3, 11, 10),
 "tomatoes":   (22, 1.1, 3.8, 0.1, 1.0, 10),
 "fusilli_ww": (340, 13.0, 63, 2.5, 9.0, 5),
 "chicken_breast": (110, 24.0, 0, 1.5, 0, 60),
 "savoy":      (27, 2.0, 4, 0.2, 3.0, 20),
 "beansprouts":(30, 3.0, 4, 0.2, 1.5, 6),
 "soy_rs":     (60, 7.0, 6, 0, 0, 3500),
 "kidney":     (100, 7.0, 14, 0.5, 6.0, 150),
 "black_beans":(110, 7.5, 15, 0.6, 7.0, 150),
 "butter_beans":(90, 6.0, 13, 0.5, 5.0, 150),
 "baking_potato": (77, 2.0, 17, 0.1, 1.8, 6),
 "mushrooms":  (13, 1.8, 0.4, 0.5, 1.0, 5),
 "pesto":      (450, 5.0, 4, 45, 1.0, 1200),
 "light_yog_sauce": (55, 10.0, 4, 0.2, 0, 50),
 "pb": (610, 26.0, 12, 50, 7.0, 120),
 "granola": (440, 9.0, 62, 15, 6.0, 50),
 "berries": (35, 0.9, 6, 0.2, 3.0, 2),
 "peppers": (30, 1.0, 5, 0.3, 1.7, 3),
 "broccoli": (35, 3.5, 3, 0.6, 3.0, 10),
 "mozzarella_light": (165, 19.0, 1, 9.0, 0, 400),
 "panko": (370, 12.0, 75, 2.0, 3.0, 300),
 "potato_mash": (77, 2.0, 17, 0.1, 1.8, 6),
 "rice_cakes": (390, 8.0, 81, 3.0, 3.0, 10),
 "beef_roast": (175, 30.0, 0, 6.0, 0, 55),
 "lamb_roast": (235, 26.0, 0, 14.5, 0, 70),
 "sprouts": (42, 3.4, 4, 0.3, 4.1, 10),
 "potato": (77, 2.0, 17, 0.1, 1.8, 6),
 "pitta": (255, 9.0, 50, 1.2, 3.5, 400),
 "orzo": (355, 12.0, 72, 1.5, 3.0, 5),
}

NAMES = {
 "bread":"Bread","yoghurt":"Fat-free Greek-style yoghurt","banana":"Banana","milk":"Semi-skimmed milk",
 "apple":"Apple","grapes":"Grapes","bagel":"Plain bagel","jam":"Jam","wrap":"Tortilla wrap",
 "nandos":"Nando's chicken (church)","spinach":"Spinach","cucumber":"Cucumber","beans":"Reduced-salt baked beans",
 "cheddar":"Mature cheddar","tuna":"Tuna in spring water","pork_roast":"Roast pork shoulder (no crackling)",
 "tin_pot":"Tinned new potatoes","oil":"Oil","parsnip":"Parsnip","carrot":"Carrot","swede":"Swede",
 "red_cabbage":"Red cabbage","gravy":"Gravy (meat juices)","rice_dry":"Rice (dry weight)","peas":"Peas",
 "sweetcorn":"Sweetcorn","chicken_roast":"Roast chicken, skin off","sweet_potato":"Sweet potato",
 "squash":"Butternut squash","red_onion":"Red onion","green_beans":"Green beans","little_gem":"Little gem",
 "rocket":"Rocket","chickpeas":"Chickpeas (drained)","olive_oil":"Olive oil","pork_mince":"5% pork mince (raw)",
 "lentils_dry":"Red lentils (dry)","tomatoes":"Chopped tomatoes","fusilli_ww":"Wholewheat fusilli (dry)",
 "chicken_breast":"Chicken breast (raw)","savoy":"Savoy cabbage","beansprouts":"Beansprouts",
 "soy_rs":"Reduced-salt soy sauce","kidney":"Kidney beans (drained)","black_beans":"Black beans (drained)",
 "butter_beans":"Butter beans (drained)","baking_potato":"Baking potato","mushrooms":"Mushrooms",
 "pesto":"Green pesto","light_yog_sauce":"Yoghurt (stirred in)","pb":"Pip & Nut peanut butter","granola":"Granola","berries":"Frozen mixed fruit","peppers":"Peppers","broccoli":"Tenderstem broccoli","mozzarella_light":"Light mozzarella","panko":"Panko breadcrumbs (egg-free)","potato_mash":"Potatoes, for mash","rice_cakes":"Unsalted rice cakes (about 5)","beef_roast":"Roast beef (cooked, lean)","lamb_roast":"Roast lamb shoulder (cooked, fat trimmed)","sprouts":"Brussels sprouts","pitta":"Wholemeal pitta","potato":"Potatoes","orzo":"Orzo (dry)",
}

def macro(items):
    t = [0]*6
    for k, g in items.items():
        v = F[k]
        for i in range(6):
            t[i] += v[i]*g/100
    return {"kcal":round(t[0]),"p":round(t[1]),"c":round(t[2]),"f":round(t[3]),"fib":round(t[4]),"na":round(t[5])}

# A = Aaron, C = Chelsea. Plan: Fri 11 Dec 2026 to Thu 7 Jan 2027 (payday to payday).
# 10 Dec feedback: no snacks (except Aaron's post-gym wrap), Aaron's pint of milk spread
# through the day, no chickpeas, Tuesday dinner is always a reheat, Christmas Day is a cheat day.
targets = {"A":{"kcal":2700,"p":185,"c":300,"f":80,"fib":30,"na":2400},
           "C":{"kcal":1500,"p":130,"c":170,"f":45,"fib":30,"na":2400}}

# Carb items the tuner may scale to land each person on their kcal target
CARBS = ["potato","rice_dry","fusilli_ww","orzo","tin_pot","baking_potato","potato_mash","sweet_potato","bread"]
CAP = {"potato":400,"rice_dry":120,"fusilli_ww":125,"orzo":120,"tin_pot":400,"baking_potato":400,"potato_mash":400,"sweet_potato":250,"bread":120}

WEEKDAY_BFAST = {"name":"Yoghurt and granola with fruit",
  "A":{"yoghurt":250,"granola":70,"banana":120,"pb":15},
  "C":{"yoghurt":200,"granola":35,"berries":80,"milk":200},
  "steps":["Chelsea: take the frozen fruit out the night before so it's thawed by morning, or microwave it for 30 seconds. Aaron: slice a banana on top and add a teaspoon of peanut butter (15g).","Spoon the yoghurt into a bowl, add the fruit, then the granola. Weigh the granola every time: a free pour is double.","Chelsea: a glass of milk (200ml) with it."]}

MILK = {"name":"Aaron's pint of milk, spread through the day","A":{"milk":568},"C":{},
  "steps":["About a glass with breakfast, one with lunch and one with dinner. It's the same pint as before, just split up."]}

M = {}
M["fryup"] = {"name":"Egg-free fry-up",
  "A":{"beans":200,"mushrooms":100,"bread":120,"oil":3},"C":{"beans":200,"mushrooms":100,"bread":40,"oil":3},
  "steps":["Fry the sliced mushrooms in a little oil.","Warm the beans.","Toast the bread and plate it all up."]}
M["beans_toast"] = {"name":"Beans on toast with cheese",
  "A":{"bread":120,"beans":200,"cheddar":20},"C":{"bread":40,"beans":200,"cheddar":15},
  "steps":["Warm the beans gently in a pan.","Toast the bread, pile the beans on and grate the cheese over."]}
M["tuna_sand"] = {"name":"Tuna and cucumber sandwich",
  "A":{"bread":80,"tuna":120,"cucumber":40,"yoghurt":20},"C":{"bread":80,"tuna":100,"cucumber":40,"yoghurt":20},
  "steps":["Mix the drained tuna with a spoon of yoghurt and black pepper (no mayo).","Fill the bread with tuna and sliced cucumber."]}
M["tuna_bb"] = {"name":"Jacket potato with tuna and butter bean salad",
  "A":{"tuna":130,"butter_beans":100,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":5,"baking_potato":250},
  "C":{"tuna":110,"butter_beans":80,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":5,"baking_potato":150},
  "steps":["Microwave a jacket potato each for 8–10 min.","Mix the drained butter beans, tuna, red onion, cucumber and lettuce.","Dress with olive oil, lemon and pepper."]}
M["tuna_jacket"] = {"name":"Jacket potato with tuna, sweetcorn and yoghurt",
  "A":{"baking_potato":300,"tuna":130,"sweetcorn":60,"yoghurt":40,"rocket":20},"C":{"baking_potato":200,"tuna":110,"sweetcorn":50,"yoghurt":40,"rocket":20},
  "steps":["Microwave the potatoes for 8–10 min.","Mix the tuna, sweetcorn, yoghurt and black pepper.","Split the potatoes, pile it on, rocket on the side."]}
M["nandos_rice"] = {"name":"Nando's chicken, rice, peas and sweetcorn",
  "A":{"nandos":150,"rice_dry":80,"peas":80,"sweetcorn":60},"C":{"nandos":130,"rice_dry":50,"peas":80,"sweetcorn":50},
  "steps":["Boil a bag of rice.","Microwave the peas and sweetcorn.","Warm the chicken or have it cold."]}
M["nandos_wrap"] = {"name":"Nando's chicken salad wrap",
  "A":{"wrap":124,"nandos":150,"little_gem":40,"cucumber":50,"red_onion":20,"yoghurt":30},"C":{"wrap":62,"nandos":130,"little_gem":40,"cucumber":50,"red_onion":20,"yoghurt":30,"apple":150},
  "steps":["Slice the chicken. Fill the wraps with lettuce, cucumber, red onion, chicken and a spoon of yoghurt with garlic and lemon.","Aaron has two wraps. Chelsea has one, with an apple."]}
M["chilli"] = {"name":"Pork and black bean chilli on rice",
  "A":{"pork_mince":150,"black_beans":80,"tomatoes":150,"red_onion":40,"sweetcorn":40,"rice_dry":75,"oil":3},
  "C":{"pork_mince":120,"black_beans":70,"tomatoes":150,"red_onion":40,"sweetcorn":40,"rice_dry":45,"oil":3},
  "batch":"Double batch: 1kg pork mince, 2 tins black beans, 4 tins tomatoes. Saturday's lunch comes out of it.",
  "steps":["Soften 2 onions and garlic in 1 tbsp oil.","Brown the mince and drain off any fat.","Add 2 tsp each of chilli powder, cumin and smoked paprika and stir for 1 min.","Add the tomatoes, drained black beans and sweetcorn and simmer for 25 min.","Serve on rice. Box the rest for Saturday."]}
M["chilli_jacket"] = {"name":"Jacket potatoes with leftover chilli",
  "A":{"baking_potato":300,"pork_mince":120,"black_beans":60,"tomatoes":120,"red_onion":30,"sweetcorn":30,"cheddar":15},
  "C":{"baking_potato":200,"pork_mince":100,"black_beans":50,"tomatoes":110,"red_onion":30,"sweetcorn":30,"cheddar":10},
  "steps":["Microwave the jacket potatoes for 8–10 min, then crisp them in the oven if you've got time.","Reheat the chilli until it's piping hot.","Top with the chilli and a little grated cheese."]}
M["kebab"] = {"name":"Chicken kebab wraps with garlic yoghurt and wedges",
  "A":{"chicken_breast":200,"wrap":62,"little_gem":40,"cucumber":50,"red_onion":20,"red_cabbage":40,"yoghurt":50,"potato":250,"oil":5},
  "C":{"chicken_breast":150,"wrap":62,"little_gem":40,"cucumber":50,"red_onion":20,"red_cabbage":40,"yoghurt":50,"potato":120,"oil":4},
  "steps":["Marinate the sliced chicken in a spoon of yoghurt with cumin, paprika, garlic and lemon for 30 min if you have time.","Cook it in a hot pan or under the grill for 8–10 min.","Cut the potatoes into wedges (skin on), toss with the oil and paprika, roast at 200C for 35 min.","Mix the rest of the yoghurt with grated garlic and a squeeze of lemon.","Fill the warmed wraps with chicken, lettuce, cucumber, onion and red cabbage, then the garlic yoghurt."]}
M["roast_pork"] = {"name":"Roast pork dinner",
  "A":{"pork_roast":220,"tin_pot":250,"oil":5,"parsnip":80,"carrot":80,"swede":80,"red_cabbage":80,"gravy":80},
  "C":{"pork_roast":160,"tin_pot":150,"oil":4,"parsnip":60,"carrot":80,"swede":80,"red_cabbage":80,"gravy":60},
  "batch":"Cooks about 2kg of pork shoulder (two small joints is fine). Keep about 700g of cooked meat back for Monday's and Tuesday's lunches and Aaron's Monday wrap.",
  "steps":["Defrosted shoulder in at 220C for 30 min for the crackling, then 160C for about 2.5 hours until it pulls apart.","Drain and rinse 3 tins of new potatoes, pat dry, toss in 1 tbsp oil and roast for the last 45 min with the parsnips.","Boil the carrot and swede together for 20 min and mash with black pepper.","Shred the red cabbage and simmer for 30 min with a splash of vinegar and a grated apple.","Skim the fat off the juices, add a low-salt stock cube and water, thicken with cornflour.","Crackling off your plates: it's most of the fat."]}
M["pork_rice"] = {"name":"Cold roast pork with rice, peas and sweetcorn",
  "A":{"pork_roast":140,"rice_dry":80,"peas":80,"sweetcorn":60},"C":{"pork_roast":110,"rice_dry":50,"peas":80,"sweetcorn":50},
  "steps":["Boil a bag of rice.","Microwave the peas and sweetcorn.","Slice the cold pork thin, or warm it in a splash of leftover gravy."]}
M["bolognese"] = {"name":"Pork bolognese with mushrooms and carrot",
  "A":{"pork_mince":150,"tomatoes":150,"red_onion":40,"mushrooms":80,"carrot":40,"fusilli_ww":90,"oil":3},
  "C":{"pork_mince":120,"tomatoes":150,"red_onion":40,"mushrooms":80,"carrot":40,"fusilli_ww":50,"oil":3},
  "batch":"Double batch: 1kg mince, 2 punnets of mushrooms, 2 grated carrots, 4 tins of tomatoes. Half is Tuesday's dinner, so Tuesday is just reheat and boil pasta.",
  "steps":["Soften 2 chopped onions, the chopped mushrooms, grated carrot and garlic in 1 tbsp oil.","Brown the mince and drain off any fat.","Add the tomatoes, half a tin of water, a low-salt stock cube and dried herbs.","Simmer for 25 min, stirring, until thick.","Cook the fusilli. Box Tuesday's half before you serve."]}
M["stirfry"] = {"name":"Chicken stir fry on rice",
  "A":{"chicken_breast":190,"savoy":100,"green_beans":80,"beansprouts":80,"peppers":60,"red_onion":40,"rice_dry":75,"oil":5,"soy_rs":5},
  "C":{"chicken_breast":150,"savoy":100,"green_beans":80,"beansprouts":80,"peppers":60,"red_onion":40,"rice_dry":45,"oil":4,"soy_rs":5},
  "steps":["Slice the chicken thin and stir fry in 1 tbsp oil until cooked through. Take it out.","Stir fry the onion, pepper, green beans and shredded savoy for 4 min, then the beansprouts for 1 min.","Add the cooked rice and fry until hot.","Chicken back in. Garlic, ginger and 1 tsp reduced-salt soy each, no more."]}
M["chicken_mash"] = {"name":"Chicken, mash, peas, carrots and gravy",
  "A":{"chicken_breast":190,"potato_mash":300,"milk":40,"peas":80,"carrot":80,"gravy":80,"oil":3},
  "C":{"chicken_breast":150,"potato_mash":200,"milk":30,"peas":80,"carrot":80,"gravy":60,"oil":3},
  "steps":["Peel and chunk the potatoes and boil for 20 min. Mash with the warm milk and black pepper.","Season the chicken with garlic and herbs and pan fry in 1 tsp oil, 6–7 min a side, or bake at 200C for 22 min.","Boil the carrots and peas.","Gravy from a low-salt stock cube and cornflour."]}
M["burrito"] = {"name":"Chicken burrito bowls",
  "A":{"chicken_breast":190,"black_beans":70,"sweetcorn":50,"peppers":80,"red_onion":40,"rice_dry":75,"little_gem":40,"yoghurt":40,"oil":4},
  "C":{"chicken_breast":150,"black_beans":60,"sweetcorn":50,"peppers":80,"red_onion":40,"rice_dry":45,"little_gem":40,"yoghurt":40,"oil":4},
  "batch":"Double batch: about 1kg chicken breast, 2 tins of black beans. Saturday's lunch is the same bowl again.",
  "steps":["Slice the chicken, peppers and onion. Toss with 1 tbsp oil, smoked paprika, cumin and garlic (no salt).","Tray bake at 220C for 20 min.","Warm the black beans and sweetcorn together.","Build the bowls: rice, beans and corn, chicken and peppers, shredded lettuce, and a spoon of yoghurt as soured cream."]}
M["pesto"] = {"name":"Chicken pesto pasta with peas and spinach",
  "A":{"chicken_breast":200,"fusilli_ww":90,"pesto":15,"peas":80,"spinach":40},
  "C":{"chicken_breast":150,"fusilli_ww":55,"pesto":12,"peas":80,"spinach":40},
  "steps":["Cook the fusilli, adding the peas for the last 3 min.","Fry the sliced chicken in a dry non-stick pan until cooked through.","Drain the pasta, saving a splash of the water. Stir in the pesto (a level tablespoon each), spinach and chicken, and loosen with the pasta water."]}
M["roast_chicken"] = {"name":"Roast chicken dinner",
  "A":{"chicken_roast":200,"tin_pot":250,"oil":5,"carrot":80,"broccoli":80,"savoy":80,"gravy":80},
  "C":{"chicken_roast":160,"tin_pot":150,"oil":4,"carrot":80,"broccoli":80,"savoy":80,"gravy":60},
  "batch":"Two whole chickens, roasted side by side: about the same price as 1kg of breast. Keep about 650g of meat back for Monday's and Tuesday's lunches and Aaron's Monday wrap.",
  "steps":["Oven to 200C. Rub the defrosted chickens with pepper, garlic and a little oil. Roast about 1 hr 20 min until the juices run clear.","Drain and rinse 3 tins of new potatoes, toss in 1 tbsp oil and roast for the last 45 min.","Boil the carrots, broccoli and shredded cabbage.","Gravy from the tray juices (skim the fat), a low-salt stock cube and cornflour.","Skin off your plates."]}
M["chicken_rice"] = {"name":"Leftover roast chicken with rice, peas and sweetcorn",
  "A":{"chicken_roast":140,"rice_dry":80,"peas":80,"sweetcorn":60},"C":{"chicken_roast":110,"rice_dry":50,"peas":80,"sweetcorn":50},
  "steps":["Boil a bag of rice.","Microwave the peas and sweetcorn.","Shred Sunday's chicken in, warm or cold."]}
M["meatballs"] = {"name":"Pork meatballs in tomato sauce with fusilli",
  "A":{"pork_mince":150,"panko":10,"tomatoes":150,"red_onion":40,"fusilli_ww":90,"oil":3,"spinach":40},
  "C":{"pork_mince":120,"panko":10,"tomatoes":150,"red_onion":40,"fusilli_ww":50,"oil":3,"spinach":40},
  "batch":"Double batch: 1kg mince, 80g panko, 4 tins of tomatoes. Half is Tuesday's dinner.",
  "steps":["Mix the mince, panko, grated garlic, dried herbs and a splash of milk. Roll into about 40 small meatballs.","Bake at 200C for 18 min.","Simmer the onion, garlic and tomatoes for 15 min. Add the meatballs and stir the spinach through.","Serve on fusilli. Box Tuesday's half."]}
M["parmesan"] = {"name":"Chicken parmesan with roast veg and tenderstem",
  "A":{"chicken_breast":200,"panko":15,"mozzarella_light":30,"tomatoes":100,"oil":5,"peppers":100,"red_onion":50,"squash":120,"broccoli":100,"potato":250},
  "C":{"chicken_breast":150,"panko":15,"mozzarella_light":25,"tomatoes":100,"oil":4,"peppers":100,"red_onion":50,"squash":120,"broccoli":100,"potato":120},
  "steps":["Oven to 200C. Chunk the peppers, red onion, squash and potatoes, toss with 1 tbsp oil and oregano, roast 35 min.","Bash each chicken breast thin. Dip in a little milk, press into the panko (no egg needed).","Bake on a lined tray for 18 min.","Spoon over tomatoes simmered with garlic and basil, top with torn light mozzarella, bake 7 more min.","Boil the tenderstem for 4 min."]}
M["shep"] = {"name":"Pork cottage pie with peas",
  "A":{"pork_mince":150,"mushrooms":60,"carrot":80,"red_onion":40,"tomatoes":60,"gravy":60,"potato_mash":300,"milk":30,"peas":80},
  "C":{"pork_mince":120,"mushrooms":60,"carrot":80,"red_onion":40,"tomatoes":60,"gravy":60,"potato_mash":200,"milk":20,"peas":80},
  "steps":["Brown 500g pork mince with the onion, diced carrot and chopped mushrooms, drain the fat.","Add a tin of tomatoes, a low-salt stock cube, 200ml water and thyme. Simmer 20 min.","Boil and mash the potatoes with a splash of milk and pepper.","Mince in a dish, mash on top, 200C for 25 min until golden.","Peas on the side."]}
M["xmas"] = {"name":"Christmas dinner: roast beef, roast lamb, three courses","A":{},"C":{},"note":"Cheat day. No numbers, nothing to log. Enjoy it, and back on plan on Boxing Day.",
  "batch":"About a 1.2kg beef topping joint and a 1.5kg lamb shoulder (or half leg) feeds the three of you with plenty left for Boxing Day.",
  "steps":["Lamb first: rub with garlic, rosemary and pepper, cover with foil and cook at 160C for 3.5–4 hours. Put it in about 4.5 hours before you want to eat.","Beef: out of the fridge 30 min before. 1 hour before eating, lamb out to rest under foil. Turn the oven to 220C and brown the beef for 20 min, then 180C for 20 min per 500g (medium).","While the beef roasts: potatoes and parsnips in, plus sprouts for the last 25 min.","Rest the beef 20 min. That's when the veg on the hob and the gravy get done.","Starter and pudding are your pick: make one of them egg-free shop-bought to save oven space."]}
M["boxing_sand"] = {"name":"Cold beef and lamb sandwiches",
  "A":{"bread":120,"beef_roast":100,"lamb_roast":50,"rocket":20},"C":{"bread":80,"beef_roast":90,"rocket":20},
  "steps":["Slice the cold meat thin. Mustard or horseradish works, go easy on the butter."]}
M["boxing_dinner"] = {"name":"Leftover roast: beef and lamb with roasties and veg",
  "A":{"beef_roast":120,"lamb_roast":80,"tin_pot":250,"sprouts":80,"carrot":80,"gravy":80,"oil":5},
  "C":{"beef_roast":110,"lamb_roast":40,"tin_pot":150,"sprouts":80,"carrot":80,"gravy":60,"oil":4},
  "steps":["Warm the sliced meat in gravy, covered, at 160C for 15 min.","Roast a tray of tinned potatoes, drained and patted dry, 200C for 40 min.","Any leftover veg from Christmas goes in. Top up with sprouts and carrots."]}


# --- tweaks: Chelsea protein up, Aaron's sodium down ---
MEATS = ["chicken_breast","pork_mince","tuna","nandos","pork_roast","chicken_roast","beef_roast"]
for k,m in M.items():
    if m.get("C"):
        m["C"] = {i:(int(round(g*1.15/5)*5) if i in MEATS else g) for i,g in m["C"].items()}
for k,m in M.items():
    if m.get("A"):
        m["A"] = {i:(int(round(g*1.2/5)*5) if i in MEATS else g) for i,g in m["A"].items()}
M["fryup"]["A"]["pb"] = 20; M["beans_toast"]["A"]["bread"] = 80
M["fryup"]["steps"].append("Aaron: peanut butter on one of the slices of toast.")
M["fryup"]["C"]["yoghurt"] = 150; M["beans_toast"]["C"]["yoghurt"] = 150
M["fryup"]["steps"].append("Chelsea: a pot of yoghurt (150g) on the side for protein, with a few of the frozen berries if you like.")
M["beans_toast"]["steps"].append("Chelsea: a pot of yoghurt (150g) on the side for protein.")
M["nandos_wrap"]["A"] = {"wrap":62,"nandos":150,"little_gem":40,"cucumber":50,"red_onion":20,"yoghurt":30,"banana":120}
M["nandos_wrap"]["steps"][1] = "One wrap each. Aaron has a banana with it, Chelsea an apple. (Two wraps plus the post-gym one put Aaron over on salt.)"


def salad_wrap(name, meat, a_g, c_g, extra):
    return {"name":name,
      "A":{"wrap":62,meat:a_g,"little_gem":40,"cucumber":50,"red_onion":20,"yoghurt":30,"banana":120},
      "C":{"wrap":62,meat:c_g,"little_gem":40,"cucumber":50,"red_onion":20,"yoghurt":30,"apple":150},
      "steps":[extra,"Fill the wraps with lettuce, cucumber, red onion, the meat and a spoon of yoghurt with garlic and lemon.","One wrap each. Aaron has a banana with it, Chelsea an apple."]}
M["pork_wrap"] = salad_wrap("Pulled pork salad wrap","pork_roast",150,130,"Pull Sunday's leftover pork into shreds, cold or warmed in a pan.")
M["chick_wrap"] = salad_wrap("Roast chicken salad wrap","chicken_roast",150,130,"Shred the last of Sunday's chicken.")
M["beef_wrap"] = salad_wrap("Christmas beef salad wrap","beef_roast",140,120,"Slice the leftover Christmas beef thin.")
M["beef_rice"] = {"name":"Cold Christmas beef with rice, peas and sweetcorn",
  "A":{"beef_roast":160,"rice_dry":80,"peas":80,"sweetcorn":60},"C":{"beef_roast":120,"rice_dry":50,"peas":80,"sweetcorn":50},
  "steps":["Boil a bag of rice.","Microwave the peas and sweetcorn.","Slice the cold beef thin, or warm it in a splash of gravy."]}
M["breast_rice"] = {"name":"Chicken, rice, peas and sweetcorn",
  "A":{"chicken_breast":170,"rice_dry":80,"peas":80,"sweetcorn":60},"C":{"chicken_breast":140,"rice_dry":50,"peas":80,"sweetcorn":50},
  "steps":["The two chicken breasts cooked extra with last night's dinner, sliced cold or warmed.","Boil a bag of rice.","Microwave the peas and sweetcorn."]}
M["stirfry"]["batch"] = "Cook 2 extra chicken breasts (about 400g) in the pan first and set them aside for Thursday's lunch."
M["parmesan"]["batch"] = "Bake 2 extra plain chicken breasts (about 400g) on the same tray for Thursday's lunch."

def leftover(name, src):
    return {"name":name, "same_as":src}

WEEK_A = {
 "Fri":{"lunch":M["tuna_bb"],"dinner":M["chilli"]},
 "Sat":{"breakfast":M["fryup"],"lunch":M["chilli_jacket"],"dinner":M["kebab"]},
 "Sun":{"breakfast":M["beans_toast"],"lunch":M["tuna_jacket"],"dinner":M["roast_pork"]},
 "Mon":{"lunch":M["pork_rice"],"dinner":M["bolognese"],"wrap_meat":"pork_roast"},
 "Tue":{"lunch":M["pork_wrap"],"dinner":leftover("Leftover bolognese (just reheat)","bolognese")},
 "Wed":{"lunch":M["tuna_sand"],"dinner":M["stirfry"]},
 "Thu":{"lunch":M["breast_rice"],"dinner":M["chicken_mash"]},
}
WEEK_B = {
 "Fri":{"lunch":M["tuna_bb"],"dinner":M["burrito"]},
 "Sat":{"breakfast":M["fryup"],"lunch":leftover("Leftover burrito bowl","burrito"),"dinner":M["pesto"]},
 "Sun":{"breakfast":M["beans_toast"],"lunch":M["tuna_jacket"],"dinner":M["roast_chicken"]},
 "Mon":{"lunch":M["chicken_rice"],"dinner":M["meatballs"],"wrap_meat":"chicken_roast"},
 "Tue":{"lunch":M["chick_wrap"],"dinner":leftover("Leftover meatballs (just reheat)","meatballs")},
 "Wed":{"lunch":M["tuna_sand"],"dinner":M["parmesan"]},
 "Thu":{"lunch":M["breast_rice"],"dinner":M["shep"]},
}

import datetime
start = datetime.date(2026,12,11)
DAYS = []
for i in range(28):
    dt = start + datetime.timedelta(days=i)
    wk = i//7 + 1
    dn = dt.strftime("%a")
    tpl = dict((WEEK_A if wk in (1,3) else WEEK_B)[dn])
    DAYS.append(dict(tpl, day=dn, date=f"{dt.day} {dt.strftime('%b')}", iso=dt.isoformat(), week=wk))

def at(iso): return next(d for d in DAYS if d["iso"]==iso)
x = at("2026-12-24"); x["note"] = "Christmas Eve. Get the lamb out of the freezer into the fridge this morning if it's frozen (beef too)."
x = at("2026-12-25"); x.update(cheat=True, breakfast=WEEKDAY_BFAST, lunch=None, dinner=M["xmas"])
x = at("2026-12-26"); x.update(breakfast=WEEKDAY_BFAST, lunch=M["boxing_sand"], dinner=M["boxing_dinner"])
x = at("2026-12-27"); x.update(dinner=M["kebab"])
x = at("2026-12-28"); x.update(lunch=M["beef_rice"], wrap_meat="beef_roast")
x = at("2026-12-29"); x.update(lunch=M["beef_wrap"])
x = at("2027-01-01"); x["note"] = "New Year's Day. Same as any Friday."

def resolve(meal):
    if meal and "same_as" in meal:
        m = dict(M[meal["same_as"]]); m["name"] = meal["name"]; m.pop("batch", None)
        m["steps"] = ["Reheat until piping hot, and cook fresh pasta or rice if it needs it. Portions are the same as last night's."]
        return m
    return meal

def tune(meals, who, goal):
    # scale carb items in lunch and dinner so the day lands on goal kcal
    adj = [m for slot, m in meals if slot in ("Lunch","Dinner") and m and any(k in CARBS for k in m.get(who,{}))]
    for _ in range(6):
        tot = sum(macro(m.get(who,{}))["kcal"] for _, m in meals if m)
        gap = goal - tot
        carb_kcal = sum(F[k][0]*g/100 for m in adj for k,g in m[who].items() if k in CARBS)
        if not carb_kcal or abs(gap) < 25: break
        f = max(0.5, min(1.8, 1 + gap/carb_kcal))
        for m in adj:
            m[who] = {k:(min(CAP[k], int(round(g*f/5)*5)) if k in CARBS else g) for k,g in m[who].items()}

WRAP = {"name":"Post-gym wrap (Aaron)","C":{},"steps":["The one snack left in the plan. Eat it before work."]}
out = []
for d in DAYS:
    meals = []
    b = d.get("breakfast") or WEEKDAY_BFAST
    meals.append(["Breakfast", {k:(dict(v) if isinstance(v,dict) else v) for k,v in b.items()}])
    meals.append(["Drinks", MILK])
    if d.get("lunch"): meals.append(["Lunch", {k:(dict(v) if isinstance(v,dict) else v) for k,v in resolve(d["lunch"]).items()}])
    if d["day"] not in ("Sat","Sun") and not d.get("cheat") and d["iso"]!="2027-01-01":
        wm = d.get("wrap_meat") or "nandos"
        w = dict(WRAP); w["A"] = {"wrap":62, wm:100, "spinach":20, "cucumber":30}
        w["name"] = "Post-gym wrap (Aaron), " + {"pork_roast":"Sunday's pork","chicken_roast":"Sunday's chicken","beef_roast":"Christmas beef"}.get(wm,"Nando's chicken")
        if wm=="nandos": w["steps"] = ["Nando's chicken from church. If it runs out, use a tin of tuna or a chicken breast cooked with dinner."]
        meals.append(["Post-gym", w])
    meals.append(["Dinner", {k:(dict(v) if isinstance(v,dict) else v) for k,v in resolve(d["dinner"]).items()}])
    if not d.get("cheat"):
        for who in "AC": tune(meals, who, targets[who]["kcal"])
    if not d.get("cheat"):
        gap = targets["A"]["kcal"] - sum(macro(m.get("A",{}))["kcal"] for _, m in meals if m)
        if gap > 150:
            gr = max(15, min(70, int(round((gap-110)/4.4/5)*5)))
            meals.append(["Pudding", {"name":"Pudding (Aaron): yoghurt and granola","A":{"yoghurt":200,"granola":gr},"C":{},
              "steps":["Part of dinner, not a snack: it's on the days without a post-gym wrap or where dinner is lighter. Chelsea skips it."]}])
    times = {"Pudding":"19:30","Breakfast":"07:00","Drinks":"All day","Lunch":"11:30","Post-gym":"15:50","Dinner":"19:00"}
    dm = []; tot = {w:{k:0 for k in targets["A"]} for w in "AC"}
    for slot, m in meals:
        e = {"time":times[slot],"slot":slot,"name":m["name"],"steps":m.get("steps",[]),"batch":m.get("batch"),"note":m.get("note")}
        for who in "AC":
            items = m.get(who,{})
            e[who] = {"items":[{"name":NAMES[k],"g":g,"unit":"ml" if k=="milk" else "g"} for k,g in items.items()],"macros":macro(items)}
            for k in tot[who]: tot[who][k] += e[who]["macros"][k]
        dm.append(e)
    out.append({"day":d["day"],"date":d["date"],"iso":d["iso"],"week":d["week"],"meals":dm,"totals":tot,"cheat":bool(d.get("cheat")),"note":d.get("note")})

for d in out:
    a, c = d["totals"]["A"], d["totals"]["C"]
    print(d["day"], d["date"], "A", a["kcal"], a["p"], a["f"], a["na"], "| C", c["kcal"], c["p"], c["f"], c["na"])

json.dump({"targets":targets,"days":out}, open("data.json","w"), indent=1)

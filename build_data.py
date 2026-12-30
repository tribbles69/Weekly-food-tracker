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
 "tomato_fresh": (18, 0.9, 3.9, 0.2, 1.2, 5),
 "potato": (77, 2.0, 17, 0.1, 1.8, 6),
 "pitta": (255, 9.0, 50, 1.2, 3.5, 400),
 "orzo": (355, 12.0, 72, 1.5, 3.0, 5),
}

F.update({
 "salmon": (208, 20.0, 0, 14.0, 0, 50),
 "beef_mince": (245, 17.5, 0, 19.5, 0, 70),
 "bacon": (200, 17.0, 0.5, 14.5, 0, 1100),
 "egg": (131, 12.6, 0.3, 9.0, 0, 140),
 "spaghetti": (355, 12.5, 71, 1.6, 3.0, 5),
 "coconut_milk": (170, 1.5, 3, 17, 0, 20),
 "tikka_paste": (230, 3.5, 13, 17, 4.0, 1600),
 "cauliflower": (30, 2.5, 3, 0.4, 2.0, 20),
 "beans_saus": (105, 5.5, 12, 3.6, 3.5, 230),
 "stuffing": (140, 4.0, 25, 2.5, 2.0, 450),
 "orange": (47, 0.9, 9, 0.1, 2.0, 1),
 "onion": (38, 1.0, 8, 0.1, 1.7, 4),
})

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
 "pesto":"Green pesto","light_yog_sauce":"Yoghurt (stirred in)","pb":"Pip & Nut peanut butter","granola":"Granola","berries":"Frozen mixed fruit","peppers":"Peppers","broccoli":"Tenderstem broccoli","mozzarella_light":"Light mozzarella","panko":"Panko breadcrumbs (egg-free)","potato_mash":"Potatoes, for mash","rice_cakes":"Unsalted rice cakes (about 5)","beef_roast":"Roast beef (cooked, lean)","lamb_roast":"Roast lamb shoulder (cooked, fat trimmed)","sprouts":"Brussels sprouts","pitta":"Wholemeal pitta","potato":"Potatoes","tomato_fresh":"Tomatoes (fresh)","orzo":"Orzo (dry)",
}

NAMES.update({"salmon":"Salmon (raw)","beef_mince":"20% beef mince (raw)","bacon":"Bacon (raw)","egg":"Eggs (2 medium)",
 "spaghetti":"Spaghetti (dry)","coconut_milk":"Coconut milk","tikka_paste":"Tikka masala paste","cauliflower":"Cauliflower",
 "beans_saus":"Beans and sausages","stuffing":"Stuffing (made up)","orange":"Orange","onion":"Onion"})

def macro(items):
    t = [0]*6
    for k, g in items.items():
        v = F[k]
        for i in range(6):
            t[i] += v[i]*g/100
    return {"kcal":round(t[0]),"p":round(t[1]),"c":round(t[2]),"f":round(t[3]),"fib":round(t[4]),"na":round(t[5])}

# A = Aaron, C = Chelsea. Plan: Fri 11 Dec 2026 to Thu 7 Jan 2027 (payday to payday).
# 10 Dec feedback: no snacks (except Aaron's post-gym wrap), Aaron's pint of milk spread
# through the day, no chickpeas, Tuesday dinner is always a reheat, Christmas Day and the Prezzo Saturday are maintenance days.
targets = {"A":{"kcal":2700,"p":185,"c":300,"f":80,"fib":30,"na":2400},
           "C":{"kcal":1500,"p":130,"c":170,"f":45,"fib":30,"na":2400}}

# Carb items the tuner may scale to land each person on their kcal target
CARBS = ["potato","rice_dry","fusilli_ww","orzo","tin_pot","baking_potato","potato_mash","sweet_potato","bread","spaghetti"]
CAP = {"potato":400,"rice_dry":120,"fusilli_ww":125,"orzo":120,"tin_pot":400,"baking_potato":400,"potato_mash":400,"sweet_potato":250,"bread":120,"spaghetti":125}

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
M["burrito"] = {"name":"Chicken burrito bowls with pico de gallo",
  "A":{"chicken_breast":190,"black_beans":70,"sweetcorn":50,"peppers":80,"red_onion":50,"tomato_fresh":100,"rice_dry":75,"little_gem":40,"yoghurt":40,"oil":4},
  "C":{"chicken_breast":150,"black_beans":60,"sweetcorn":50,"peppers":80,"red_onion":50,"tomato_fresh":100,"rice_dry":45,"little_gem":40,"yoghurt":40,"oil":4},
  "batch":"Double batch: about 1kg chicken breast, 2 tins of black beans. Saturday's lunch is the same bowl again.",
  "steps":["Slice the chicken, peppers and onion. Toss with 1 tbsp oil, smoked paprika, cumin and garlic (no salt).","Tray bake at 220C for 20 min.","Warm the black beans and sweetcorn together.","Pico de gallo while it cooks: finely dice 4 tomatoes (seeds scooped out so it isn't watery), half a red onion and a handful of coriander. Add the juice of a lime and black pepper (no salt). A little chopped jalapeño if you like heat. Make half fresh again for Saturday's leftovers.","Build the bowls: rice, beans and corn, chicken and peppers, shredded lettuce, pico de gallo, and a spoon of yoghurt as soured cream."]}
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
M["xmas"] = {"name":"Christmas dinner: roast beef, roast lamb, three courses","A":{},"C":{},"note":"Maintenance day. No numbers, nothing to log. Enjoy it, and back on plan on Boxing Day.",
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
M["breast_wrap"] = salad_wrap("Chicken salad wrap","chicken_breast",150,130,"Slice the 2 chicken breasts cooked last night.")
M["beef_rice"] = {"name":"Cold Christmas beef with rice, peas and sweetcorn",
  "A":{"beef_roast":160,"rice_dry":80,"peas":80,"sweetcorn":60},"C":{"beef_roast":120,"rice_dry":50,"peas":80,"sweetcorn":50},
  "steps":["Boil a bag of rice.","Microwave the peas and sweetcorn.","Slice the cold beef thin, or warm it in a splash of gravy."]}
M["breast_rice"] = {"name":"Chicken, rice, peas and sweetcorn",
  "A":{"chicken_breast":170,"rice_dry":80,"peas":80,"sweetcorn":60},"C":{"chicken_breast":140,"rice_dry":50,"peas":80,"sweetcorn":50},
  "steps":["The two chicken breasts cooked extra with last night's dinner, sliced cold or warmed. (Mon 14 Dec: cook 2 fresh breasts now, 6-7 min a side in a pan.)","Boil a bag of rice.","Microwave the peas and sweetcorn."]}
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
for i in range(31):
    dt = start + datetime.timedelta(days=i)
    wk = i//7 + 1
    dn = dt.strftime("%a")
    tpl = dict((WEEK_A if wk in (1,3) else WEEK_B)[dn])
    DAYS.append(dict(tpl, day=dn, date=f"{dt.day} {dt.strftime('%b')}", iso=dt.isoformat(), week=wk))

def at(iso): return next(d for d in DAYS if d["iso"]==iso)
M["prezzo"] = {"name":"Lunch out at Prezzo","A":{},"C":{},"note":"Maintenance day: eat what you fancy, no logging. A grilled chicken or pasta main keeps it sensible."}
M["simple_tea"] = {"name":"Simple tea: beans on toast with cheese (or a jacket if you're hungry)",
  "A":{"bread":80,"beans":200,"cheddar":20},"C":{"bread":40,"beans":200,"cheddar":15},
  "steps":["Light after the meal out. Warm the beans, toast the bread, grate the cheese over. Skip it if you're still full."]}
x = at("2026-12-19"); x.update(offplan="Meal out at Prezzo. Maintenance day: no numbers to hit, nothing to log. Simple tea in the evening, then back on plan tomorrow.", lunch=M["prezzo"], dinner=M["simple_tea"])
x = at("2026-12-20"); x.update(lunch=None, note="Out at lunchtime, so no lunch on the plan. Dinner and Aaron's pudding are a bit bigger to make up.")
x = at("2026-12-14"); x.update(lunch=M["breast_rice"], wrap_meat=None, note="No pork left from Sunday (you had salmon), so today's lunch is chicken breast. Pan-fry 2 extra breasts (about 400g) while the bolognese simmers tonight: they're Tuesday's lunch wraps.")
x = at("2026-12-15"); x.update(lunch=M["breast_wrap"])
x = at("2026-12-24"); x["note"] = "Christmas Eve. Get the lamb out of the freezer into the fridge this morning if it's frozen (beef too)."
x = at("2026-12-25"); x.update(cheat=True, offplan="Christmas Day. Maintenance day: no numbers and nothing to log. Breakfast as normal, then enjoy dinner. Back on plan on Boxing Day.", breakfast=WEEKDAY_BFAST, lunch=None, dinner=M["xmas"])
x = at("2026-12-26"); x.update(breakfast=WEEKDAY_BFAST, lunch=M["boxing_sand"], dinner=M["boxing_dinner"])
x = at("2026-12-27"); x.update(dinner=M["kebab"])
x = at("2026-12-28"); x.update(lunch=M["beef_rice"], wrap_meat="beef_roast")
x = at("2026-12-29"); x.update(lunch=M["beef_wrap"])
x = at("2027-01-01"); x["note"] = "New Year's Day. Same as any Friday."

# 17 Dec: reduced-salt baked beans added to tonight's dinner
import copy
M["chicken_mash_beans"] = copy.deepcopy(M["chicken_mash"])
M["chicken_mash_beans"]["name"] = "Chicken, mash, peas, carrots, gravy and beans"
M["chicken_mash_beans"]["A"]["beans"] = 200
M["chicken_mash_beans"]["C"]["beans"] = 150
M["chicken_mash_beans"]["steps"].insert(3, "Warm the reduced-salt baked beans in a small pan.")
x = at("2026-12-17"); x.update(dinner=M["chicken_mash_beans"])

# 18 Dec: pork mince instead of chicken (chicken-heavy week). Sat 19 lunch is Prezzo, so a single batch.
M["burrito_pork"] = copy.deepcopy(M["burrito"])
M["burrito_pork"]["name"] = "Pork mince burrito bowls with pico de gallo"
for who, g in (("A",180),("C",140)):
    M["burrito_pork"][who].pop("chicken_breast"); M["burrito_pork"][who]["pork_mince"] = g
    M["burrito_pork"][who] = {"pork_mince":g, **M["burrito_pork"][who]}
M["burrito_pork"]["batch"] = "Single batch: about 320g of 5% pork mince (freeze the rest of a 500g pack) and 1 tin of black beans. No leftovers needed, as Saturday lunch is Prezzo."
M["burrito_pork"]["steps"] = [
 "Soften the sliced peppers and half the red onion in 1 tbsp oil for 5 min.",
 "Add the mince and brown it, breaking it up. Drain off any fat.",
 "Stir in smoked paprika, cumin, a little chilli powder and garlic (no salt) for 1 min, then a splash of water and simmer for 5 min.",
 "Warm the black beans and sweetcorn together.",
 "Pico de gallo while it cooks: finely dice 2 tomatoes (seeds scooped out), the rest of the red onion and a handful of coriander. Add the juice of half a lime and black pepper (no salt).",
 "Build the bowls: rice, beans and corn, the mince and peppers, shredded lettuce, pico de gallo, and a spoon of yoghurt as soured cream."]
x = at("2026-12-18"); x.update(dinner=M["burrito_pork"])

# ---------- 28 Dec to 10 Jan: budget fortnight, built round what's already in ----------
# Shop is about £70 all in, plus about £10 of Iceland party food for New Year's Eve. Deload month, so no post-gym wrap. Chelsea can have eggs; Aaron and MJ can't.
B_BFAST = {"name":"Granola and yoghurt with fruit",
  "A":{"granola":80,"yoghurt":110,"banana":120},"C":{"granola":40,"yoghurt":85,"orange":120,"milk":100},
  "steps":["Yoghurt, fruit, then the granola. Weigh the granola.","Chelsea: an apple or a few berries work too once the oranges run out."]}
def meal(name, A, C, steps, batch=None):
    return {"name":name,"A":A,"C":C,"steps":steps,"batch":batch}
def egg_toast(extra):
    return meal("Beans on toast with cheese (Chelsea: eggs on toast)",
      {"bread":120,"beans":270,"cheddar":40},{"bread":60,"egg":100,"beans":140},
      ["Warm one tin of beans and split it: about two thirds Aaron, one third Chelsea.","Aaron: beans on toast with the cheese grated over.","Chelsea: 2 eggs, scrambled or boiled, on toast with the rest of the beans. Use a separate pan and utensils, and wash up well: Aaron and MJ can't have egg.", extra])
tuna_pasta = meal("Tuna and sweetcorn pasta",
  {"tuna":110,"fusilli_ww":80,"sweetcorn":80,"yoghurt":30},{"tuna":94,"fusilli_ww":45,"sweetcorn":70,"yoghurt":30},
  ["Boil the fusilli, adding the sweetcorn for the last 3 min.","Drain, cool a little, and stir in 2 drained tins of tuna, the yoghurt and black pepper."])
tuna_jkt = meal("Jacket potato with tuna and sweetcorn",
  {"baking_potato":300,"tuna":110,"sweetcorn":80,"cheddar":20},{"baking_potato":180,"tuna":94,"sweetcorn":70,"yoghurt":30},
  ["Microwave the potatoes for 8–10 min.","Mix 2 drained tins of tuna with the sweetcorn and black pepper, and pile it on."])
bolog = meal("Beef bolognese with spaghetti",
  {"beef_mince":180,"tomatoes":200,"mushrooms":80,"onion":50,"carrot":50,"spaghetti":80},{"beef_mince":130,"tomatoes":180,"mushrooms":80,"onion":50,"carrot":50,"spaghetti":40},
  ["Brown the mince in a dry pan and drain off the fat.","Add 2 chopped onions, the mushrooms, grated carrot and garlic for 5 min.","Add the tomatoes and dried herbs and simmer for 25 min.","Box up Tuesday's lunch before you serve."],
  "All 600g of beef mince, 2 tins of tomatoes and half the mushrooms. A bit under half is Tuesday's lunch. Fry the rest of the mushrooms and freeze them for Saturday.")
bolog_jkt = meal("Jacket potato with leftover bolognese",
  {"baking_potato":300,"beef_mince":160,"tomatoes":180,"mushrooms":60,"onion":40},{"baking_potato":180,"beef_mince":130,"tomatoes":160,"mushrooms":60,"onion":40},
  ["Microwave the potatoes for 8–10 min.","Reheat the bolognese until it's piping hot and spoon it over."])
nandos_t = meal("Nando's chicken, wedges and sweetcorn",
  {"nandos":200,"potato":350,"oil":5,"sweetcorn":100},{"nandos":160,"potato":200,"oil":4,"sweetcorn":80},
  ["Get the Nando's chicken out of the freezer on Monday night.","Cut the potatoes into wedges, toss in the oil and paprika, and roast at 200C for 35 min.","Heat the chicken until it's piping hot. Microwave the sweetcorn.","Keep the rest of the chicken in the fridge for tomorrow's lunch. Leave the portion for Friday in the freezer."])
nandos_r = meal("Nando's chicken with rice and sweetcorn",
  {"nandos":150,"rice_dry":80,"sweetcorn":80},{"nandos":130,"rice_dry":50,"sweetcorn":70},
  ["Boil a bag of rice.","Microwave the sweetcorn.","Have the chicken cold or warm it through until piping hot."])
salmon1 = meal("Roast salmon, potatoes and sprouts",
  {"salmon":230,"potato":300,"oil":3,"sprouts":120},{"salmon":170,"potato":170,"oil":3,"sprouts":120},
  ["Move the salmon to the fridge on Tuesday night.","Roast the potatoes at 200C for 40 min, with the sprouts in for the last 25.","Bake the whole side of salmon for the last 18–20 min.","Serve half. Chill the other half as soon as it's cool for tomorrow."],
  "Cook the whole side. Half is tomorrow's pasta.")
salmon2 = meal("Salmon and pepper pasta",
  {"salmon":230,"fusilli_ww":90,"peppers":100,"onion":50,"yoghurt":30},{"salmon":170,"fusilli_ww":45,"peppers":100,"onion":50,"yoghurt":30},
  ["Boil the fusilli.","Fry the peppers and onion until soft.","Flake in yesterday's salmon and heat it through, then stir in the pasta, yoghurt and black pepper."])
nandos_w = meal("Nando's chicken wraps",
  {"wrap":124,"nandos":150,"savoy":60,"carrot":40,"yoghurt":30},{"wrap":62,"nandos":130,"savoy":60,"carrot":40,"yoghurt":30},
  ["Shred the cabbage and carrot and mix with the yoghurt for a quick slaw.","Fill the wraps with slaw and chicken. Two wraps for Aaron, one for Chelsea."])
roast_ch = meal("Roast whole chicken, potatoes, carrots and sprouts",
  {"chicken_roast":180,"potato":350,"oil":5,"carrot":100,"sprouts":100,"gravy":80},{"chicken_roast":130,"potato":180,"oil":4,"carrot":100,"sprouts":100,"gravy":60},
  ["Move the chicken to the fridge on Wednesday night so it's fully thawed.","Roast at 190C for about 1 hr 20 min, until the juices run clear.","Potatoes in for the last 50 min.","Boil the carrots and sprouts. Gravy from the juices, fat skimmed off."])
bac_mush = meal("Chicken, bacon and mushroom pasta",
  {"chicken_breast":200,"bacon":50,"mushrooms":80,"onion":50,"fusilli_ww":90,"cheddar":20},{"chicken_breast":130,"bacon":35,"mushrooms":80,"onion":50,"fusilli_ww":45,"cheddar":10},
  ["Fry the bacon until crisp, then the sliced chicken until cooked through.","Add the onion and the mushrooms from the freezer.","Stir in the cooked pasta with a splash of its water, and the cheese."],
  "About 400g of chicken breast. Cook MJ's piece plain first.")
roast_pk = meal("Roast pork, potatoes, cabbage and sprouts",
  {"pork_roast":210,"potato":300,"oil":5,"savoy":80,"sprouts":100,"stuffing":50,"gravy":80},{"pork_roast":150,"potato":150,"oil":4,"savoy":80,"sprouts":100,"stuffing":30,"gravy":60},
  ["Move the pork to the fridge on Friday night.","220C for 30 min for the crackling, then 160C for about 2.5 hours until it pulls apart.","Potatoes in for the last 50 min.","Boil the cabbage and sprouts. Gravy from the juices, fat skimmed off.","Stuffing: check the packet is egg-free."],
  "Roast two joints. The second covers Monday's lunch, Monday's stir fry and Tuesday's lunch.")
pork_rice2 = meal("Leftover pork with rice, sweetcorn and carrot",
  {"pork_roast":140,"rice_dry":80,"sweetcorn":80,"carrot":60},{"pork_roast":110,"rice_dry":45,"sweetcorn":70,"carrot":60},
  ["Boil a bag of rice.","Slice the pork thin and have it cold, or heat it until piping hot."])
pork_sf = meal("Pork stir fry on rice",
  {"pork_roast":170,"savoy":100,"peppers":80,"carrot":60,"onion":50,"rice_dry":75,"oil":5},{"pork_roast":130,"savoy":100,"peppers":80,"carrot":60,"onion":50,"rice_dry":40,"oil":3},
  ["Shred Sunday's pork and put tomorrow's half straight back in the fridge.","Stir fry a double lot of onion, carrot, peppers and cabbage with garlic for 5 min. Box half with half the rice and chill it within an hour.","Add tonight's pork to the pan until it's piping hot, and serve on rice."],
  "Double batch of veg and rice: the other half is tomorrow's lunch, ready for when you're back from the food bank.")
pork_sf_left = copy.deepcopy(pork_sf)
pork_sf_left.update(name="Leftover pork stir fry", batch=None, steps=["Fry the boxed veg and rice with the cold pork until it's all piping hot. Doing it this way means the pork only gets reheated once."])
tray = meal("Chicken breast and potato traybake",
  {"chicken_breast":200,"potato":350,"carrot":80,"onion":60,"cauliflower":120,"oil":6},{"chicken_breast":150,"potato":180,"carrot":80,"onion":60,"cauliflower":120,"oil":4},
  ["Potatoes, carrot and onion in a tray with the oil, garlic and paprika. 200C for 20 min.","Add the chicken and cauliflower for another 25 min, until the chicken is cooked through."])
tikka = meal("Chicken tikka masala with cauliflower and rice",
  {"chicken_breast":180,"tikka_paste":25,"tomatoes":130,"coconut_milk":70,"cauliflower":120,"onion":50,"rice_dry":75},{"chicken_breast":130,"tikka_paste":20,"tomatoes":120,"coconut_milk":50,"cauliflower":120,"onion":50,"rice_dry":40},
  ["Cook MJ's piece of chicken plain first.","Fry the onion, then the paste for 1 min, then the diced chicken.","Add 2 tins of tomatoes and simmer for 20 min with the cauliflower. Stir in the coconut milk at the end.","Serve on rice. Aaron: stir in some lentils or chickpeas if you're hungry."],
  "Double batch: about 600g of chicken. Half is tomorrow's lunch.")
M["tikka2"] = tikka
lamb = meal("Slow-cooked lamb with carrots, butter beans and potatoes",
  {"lamb_roast":180,"butter_beans":130,"carrot":100,"onion":60,"tomatoes":120,"potato":300},{"lamb_roast":120,"butter_beans":100,"carrot":100,"onion":60,"tomatoes":100,"potato":130},
  ["Move the lamb to the fridge on Wednesday morning.","Lamb, onion, carrots, garlic and a tin of tomatoes in a lidded dish at 150C for about 3.5 hours.","Add the drained butter beans for the last 30 min.","Pull the meat off the bone and trim the fat. Serve with boiled potatoes."])
bac_tom = meal("Chicken, bacon and tomato pasta",
  {"chicken_breast":190,"bacon":50,"tomatoes":200,"onion":50,"fusilli_ww":90},{"chicken_breast":140,"bacon":35,"tomatoes":180,"onion":50,"fusilli_ww":45},
  ["Fry the bacon, then the chicken until cooked through, then the onion and garlic.","Add a tin of tomatoes, or one of the jars of pasta sauce, and simmer for 15 min.","Stir through the pasta."])
wraps9 = meal("Chicken tikka wraps with mint yoghurt and rice",
  {"chicken_breast":190,"wrap":62,"tikka_paste":20,"yoghurt":50,"little_gem":40,"cucumber":60,"peppers":80,"onion":50,"sweetcorn":50,"rice_dry":60,"oil":3},{"chicken_breast":140,"wrap":62,"tikka_paste":15,"yoghurt":50,"little_gem":40,"cucumber":60,"peppers":80,"onion":50,"sweetcorn":50,"rice_dry":20,"oil":3},
  ["Slice the chicken. Cook MJ's piece plain first.","Coat the rest in the tikka paste (about 2 tablespoons) with a squeeze of lemon if you have one. Leave it 30 min, or all afternoon in the fridge.","Mint yoghurt: chop a small handful of mint into 100g of yoghurt with a little grated garlic and black pepper.","Fry the peppers and most of the onion in the oil on a high heat, then the chicken for 8–10 min until it's cooked through and charred at the edges.","Warm the wraps. Fill with shredded little gem, sliced cucumber, a bit of raw onion, the chicken and peppers, then the mint yoghurt. Rice and sweetcorn on the side."])
beans_s = meal("Beans and sausages on toast",
  {"beans_saus":400,"bread":80},{"beans_saus":300,"bread":40},
  ["Warm 2 tins, toast the bread, done. Check the tin's label for egg."])
roast_pk2 = copy.deepcopy(roast_pk)
roast_pk2["name"] = "Roast pork, potatoes, broccoli and sprouts"
for w in "AC": roast_pk2[w] = {("broccoli" if k=="savoy" else k):g for k,g in roast_pk2[w].items()}
roast_pk2["steps"] = [s.replace("cabbage","broccoli") for s in roast_pk["steps"]]
roast_pk2["batch"] = "The last joint. Any leftovers do Monday's lunch on payday."
egg_pasta = copy.deepcopy(tuna_pasta)
egg_pasta["name"] = "Tuna and sweetcorn pasta (Chelsea: eggs on toast)"
egg_pasta["A"]["tuna"] = 102
egg_pasta["C"] = {"bread":80,"egg":100,"apple":120}
egg_pasta["steps"] = ["Aaron: boil the fusilli with the sweetcorn, drain, and stir in a tin of tuna, the yoghurt and pepper.","Chelsea: the last 2 eggs on toast with an apple. Check the best-before date, and use a separate pan and utensils."]

salmon3 = meal("Salmon roast dinner, potatoes, carrots and sprouts",
  {"salmon":270,"potato":300,"oil":5,"carrot":100,"sprouts":100},{"salmon":230,"potato":170,"oil":4,"carrot":100,"sprouts":100},
  ["Check tonight that the salmon is in the fridge and thawing.","Potatoes in at 200C for about 50 min. Carrots and sprouts on the tray for the last 25.","Bake the whole side of salmon for the last 18-20 min, until it flakes easily and is hot through.","Stuffing on the side if you fancy it: check the packet is egg-free."],
  "The whole side, split three ways. The amounts shown are yours and Chelsea's; the rest is your guest's.")
party = meal("New Year's Eve party food (Iceland)",{},{},
  ["Shortlist: duck spring rolls, chicken goujons (Moy Park), duck gyoza, prawn toast, 18-pack filo prawns, mini chicken bakes, garlic and herb prawns, and halloumi fries only if the pack has no egg warning.","Mini chocolate eclairs contain egg, so they are for Chelsea only, kept on a separate plate. Get Aaron and MJ an egg-free pudding.","Check every pack for egg, including 'may contain': Aaron and MJ are both allergic. Mozzarella sticks, mini sausage rolls and most of the chicken skewers carry a 'may contain egg' warning.","Cook everything from frozen, following each pack.","Carrot sticks, berries and a garlic yoghurt dip on the side."])
moved = meal("Something else tonight",{},{},["The salmon has moved to tomorrow's lunch. Check it's in the fridge."])
BUDGET = {
 "2026-12-28":(tuna_pasta,bolog,"Plain pasta with cheese, or a ham sandwich","Plain spaghetti, cheese, broccoli","Sainsbury's order today. Split the chicken breast into 500g bags and freeze it. Get the Nando's chicken out for tomorrow."),
 "2026-12-29":(bolog_jkt,nandos_t,"Cheese and ham sandwich, apple","Nuggets, wedges, sprouts","No food bank today. Salmon into the fridge tonight."),
 "2026-12-30":(nandos_r,moved,"Hoops on toast with cheese","Picky tea: ham, chorizo, cheese, strawberries and blueberries, wrap","Whole chicken and Friday's Nando's into the fridge tonight."),
 "2026-12-31":(salmon3,party,"Ham and cheese wrap, berries","Party food: nuggets, fries, garlic bread, and any egg-free bits she fancies","Iceland trip early: shops can shut early on New Year's Eve."),
 "2027-01-01":(nandos_w,roast_ch,"Plain pasta, cheese, broccoli","Roast chicken, fries, sprouts","New Year's Day. Pork joints (two of them) and 400g of chicken breast into the fridge tonight."),
 "2027-01-02":(egg_toast("Nice easy weekend one."),bac_mush,"Hoops on toast","Plain pasta, plain chicken, cheese",None),
 "2027-01-03":(tuna_jkt,roast_pk,"Ham and cheese wrap, apple","Roast pork or ham, cabbage, sprouts","Two joints in the oven today. A bag of chicken breast into the fridge tonight."),
 "2027-01-04":(pork_rice2,pork_sf,"Cheese and ham sandwich (if she's not at school)","Chicken skewers and rice","Small top-up today: bananas, broccoli, berries, mint, little gem and a cucumber. Chicken for tomorrow's traybake into the fridge."),
 "2027-01-05":(pork_sf_left,tray,"Noodles with leftover chicken (if she's not at school)","Picky tea: ham, chorizo, cheese, raspberries and blueberries, wrap","Food bank until 12. Lunch is ready to reheat. Chicken for the tikka into the fridge tonight."),
 "2027-01-06":(egg_pasta,tikka,None,"Plain chicken, rice, broccoli","Lamb into the fridge this morning."),
 "2027-01-07":({"name":"Leftover chicken tikka masala","same_as":"tikka2"},lamb,None,"Nuggets, fries, sprouts","Chicken for tomorrow's pasta into the fridge tonight."),
 "2027-01-08":(meal("Beans on toast with cheese",{"bread":120,"beans":240,"cheddar":40},{"bread":80,"beans":170,"cheddar":25},["Warm one tin of beans, toast the bread, grate the cheese over."]),bac_tom,None,"Plain pasta, garlic bread, chorizo","Last bag of chicken and the last pork joint into the fridge tonight. Keep 100g of yoghurt back for tomorrow's mint yoghurt."),
 "2027-01-09":(tuna_jkt,wraps9,"Hoops on toast with cheese","Chicken and cheese wrap",None),
 "2027-01-10":(beans_s,roast_pk2,"Ham and cheese sandwich, apple","Picky tea, or your roast","Last day of the plan. Payday tomorrow."),
}
for iso,(l,d_,ml,mt,n) in BUDGET.items():
    x = at(iso); x.pop("wrap_meat",None)
    x.update(budget=True, breakfast=B_BFAST, lunch=l, dinner=d_, note=n, mj={"Lunch":ml,"Dinner":mt})

at("2026-12-31").update(offplan="New Year's Eve. Salmon roast for lunch with a guest, party food with the girls for dinner. No numbers today.")
at("2026-12-30").update(offplan="The salmon moved to tomorrow, so no numbers today.")

def shop(aisle, name, n, price): return {"aisle":aisle,"name":name,"n":n,"price":price}
BUDGET_SHOP = [
 {"id":"2026-12-28","label":"Online order, Mon 28 Dec","shop":"Mon 28 Dec","items":[
  shop("Meat","Chicken breast fillets 2kg",1,12.29), shop("Meat","Ham",1,2.50), shop("Meat","Chorizo slices",1,1.75),
  shop("Fridge","Semi-skimmed milk 4 pints",4,7.00), shop("Fridge","Mature cheddar",2,4.90), shop("Fridge","Fat-free Greek-style yoghurt 1kg",3,5.70),
  shop("Fruit and veg","Onions 1kg",1,1.00), shop("Fruit and veg","Garlic",1,0.30), shop("Fruit and veg","Carrots 1kg",1,0.75), shop("Fruit and veg","Peppers x3",1,1.40), shop("Fruit and veg","Bananas x5",2,1.70), shop("Fruit and veg","Broccoli",1,0.65), shop("Fruit and veg","Fresh strawberries 250g (MJ)",1,2.85), shop("Fruit and veg","Fresh blueberries 150g (MJ)",1,2.20),
  shop("Bakery","Bread 800g",4,2.20), shop("Bakery","Tortilla wraps x8 (check egg-free)",2,2.40),
  shop("Frozen","Chicken breast nuggets 1kg (check egg-free)",1,3.67), shop("Frozen","French fries 900g",1,2.20), shop("Frozen","Garlic bread (check egg-free)",1,1.00),
  shop("Tins and dry","Tuna in spring water 4-pack",1,2.49), shop("Tins and dry","Baked beans",3,0.93), shop("Tins and dry","Gravy and stuffing (check egg-free)",1,2.00)],
  "notes":["Keep the basket over £50 after Nectar discounts, or delivery can cost up to £7.50. Click & Collect is free over £40.",
           "Turn off substitutions for the wraps, nuggets, garlic bread and stuffing, in case a swap contains egg.",
           "Freeze 2 of the loaves, and any milk that won't stay in date (pour a little out first).",
           "Everything else is already in: pasta, rice, potatoes, tinned tomatoes, granola, noodles, hoops, Babybel, sweetcorn, sprouts, cauliflower and the freezer meat. The plan uses about 8kg of potatoes, so grab a bag if you have less than that.",
           "The meals count on three pork joints of about 1.5kg each. If it's 1.5kg in total, add another 1kg of chicken breast (£7)."]},
 {"id":"2027-01-04","label":"Top-up, Mon 4 Jan","shop":"Mon 4 Jan","items":[
  shop("Fruit and veg","Bananas x5",1,0.85), shop("Fruit and veg","Broccoli",1,0.65), shop("Fruit and veg","Fresh mint 30g",1,0.55), shop("Fruit and veg","Cucumber",1,0.99), shop("Fruit and veg","Little gem x2",1,0.85), shop("Fruit and veg","Fresh raspberries 150g (MJ)",1,2.30), shop("Fruit and veg","Fresh blueberries 150g (MJ)",1,2.20)],
  "notes":["Just the fresh bits, from any shop. This has to last to Sun 10 Jan. Payday is Mon 11 Jan.","The mint, cucumber and little gem are for Saturday's tikka wraps. Stand the mint in a glass of water in the fridge."]}]
for w in BUDGET_SHOP: w["total"] = round(sum(i["price"] for i in w["items"]),2)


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
    if d["day"] not in ("Sat","Sun") and not (d.get("cheat") or d.get("offplan")) and d["iso"]!="2027-01-01" and not d.get("budget"):
        wm = d.get("wrap_meat") or "nandos"
        w = dict(WRAP); w["A"] = {"wrap":62, wm:100, "spinach":20, "cucumber":30}
        w["name"] = "Post-gym wrap (Aaron), " + {"pork_roast":"Sunday's pork","chicken_roast":"Sunday's chicken","beef_roast":"Christmas beef"}.get(wm,"Nando's chicken")
        if wm=="nandos": w["steps"] = ["Nando's chicken from church. If it runs out, use a tin of tuna or a chicken breast cooked with dinner."]
        meals.append(["Post-gym", w])
    meals.append(["Dinner", {k:(dict(v) if isinstance(v,dict) else v) for k,v in resolve(d["dinner"]).items()}])
    if not (d.get("cheat") or d.get("offplan")):
        for who in "AC": tune(meals, who, targets[who]["kcal"])
    if not (d.get("cheat") or d.get("offplan")):
        pud = {"A":{},"C":{}}
        for w, yog in (("A",200),("C",150)):
            gap = targets[w]["kcal"] - sum(macro(m.get(w,{}))["kcal"] for _, m in meals if m)
            if gap > 150:
                gr = max(15, min(70, int(round((gap-yog*0.55)/4.4/5)*5)))
                if d.get("budget"):
                    pud[w] = {"granola":max(15, min(90, int(round(gap/4.4/5)*5)))}
                    continue
                pud[w] = {"yoghurt":yog,"granola":gr}
                if gap > 450: pud[w]["banana"] = 120
                if w == "A" and gap > 650: pud[w]["pb"] = 20; pud[w]["yoghurt"] = 300
        if pud["A"] or pud["C"]:
            who_ = "Aaron and Chelsea" if pud["A"] and pud["C"] else ("Aaron" if pud["A"] else "Chelsea")
            meals.append(["Pudding", {"name":f"Pudding ({who_}): " + ("granola with some of your milk" if d.get("budget") else "yoghurt and granola"),"A":pud["A"],"C":pud["C"],
              "steps":["Part of dinner, not a snack: it's on days where the meals come in light."]}])
    times = {"Pudding":"19:30","Breakfast":"07:00","Drinks":"All day","Lunch":"11:30","Post-gym":"15:50","Dinner":"19:00"}
    dm = []; tot = {w:{k:0 for k in targets["A"]} for w in "AC"}
    for slot, m in meals:
        e = {"time":times[slot],"slot":slot,"name":m["name"],"steps":m.get("steps",[]),"batch":m.get("batch"),"note":m.get("note"),"mj":d.get("mj",{}).get(slot)}
        for who in "AC":
            items = m.get(who,{})
            e[who] = {"items":[{"name":NAMES[k],"g":g,"unit":"ml" if k=="milk" else "g"} for k,g in items.items()],"macros":macro(items)}
            for k in tot[who]: tot[who][k] += e[who]["macros"][k]
        dm.append(e)
    out.append({"day":d["day"],"date":d["date"],"iso":d["iso"],"week":d["week"],"meals":dm,"totals":tot,"cheat":bool(d.get("cheat") or d.get("offplan")),"offplan":d.get("offplan"),"note":d.get("note")})

for d in out:
    a, c = d["totals"]["A"], d["totals"]["C"]
    print(d["day"], d["date"], "A", a["kcal"], a["p"], a["f"], a["na"], "| C", c["kcal"], c["p"], c["f"], c["na"])


# ---------- Weekly Sainsbury's shopping lists (Mon to Sun, prices checked 11 Dec 2026) ----------
import math
REV = {v:k for k,v in NAMES.items()}
# key: (product, pack size in g/ml, price, aisle)
PACKS = {
 "chicken_breast":("Chicken breast fillets 2kg",2000,12.29,"Meat"),
 "pork_mince":("5% fat pork mince 500g",500,2.49,"Meat"),
 "tuna":("Tuna in spring water 4x145g",408,2.49,"Tins and dry"),
 "yoghurt":("Fat-free Greek-style yoghurt 1kg",1000,1.90,"Fridge"),
 "milk":("Semi-skimmed milk 6 pints",3408,2.40,"Fridge"),
 "cheddar":("Mature cheddar 400g",400,3.00,"Fridge"),
 "mozzarella_light":("Light mozzarella 125g",125,0.75,"Fridge"),
 "granola":("Simply Granola 1kg",1000,2.65,"Tins and dry"),
 "pb":("Peanut butter 340g",340,1.95,"Tins and dry"),
 "berries":("Frozen mixed fruit 750g",750,2.50,"Frozen"),
 "peas":("Frozen peas 900g",900,1.35,"Frozen"),
 "sweetcorn":("Frozen sweetcorn 1kg",1000,1.30,"Frozen"),
 "bread":("Wholemeal bread 800g",800,0.85,"Bakery"),
 "wrap":("Tortilla wraps x8",496,1.20,"Bakery"),
 "beans":("Reduced-salt baked beans 4-pack",1660,2.00,"Tins and dry"),
 "black_beans":("Black beans tin",240,0.65,"Tins and dry"),
 "butter_beans":("Butter beans tin",240,0.65,"Tins and dry"),
 "tomatoes":("Chopped tomatoes 4-pack",1600,1.80,"Tins and dry"),
 "tin_pot":("Tinned new potatoes 300g",180,0.40,"Tins and dry"),
 "rice_dry":("Long grain rice 1kg",1000,1.10,"Tins and dry"),
 "fusilli_ww":("Wholewheat fusilli 500g",500,0.75,"Tins and dry"),
 "panko":("Panko breadcrumbs (check egg-free)",150,1.10,"Tins and dry"),
 "pesto":("Green pesto 190g",190,1.20,"Tins and dry"),
 "potato":("Potatoes 2.5kg",2500,1.85,"Fruit and veg"),
 "tomato_fresh":("Salad tomatoes x6",500,0.95,"Fruit and veg"),
 "banana":("Bananas x5",600,0.85,"Fruit and veg"),
 "apple":("Apples x6",900,1.40,"Fruit and veg"),
 "mushrooms":("Mushrooms 300g",300,0.90,"Fruit and veg"),
 "red_onion":("Red onions x3",450,0.85,"Fruit and veg"),
 "peppers":("Peppers x3",450,1.40,"Fruit and veg"),
 "cucumber":("Cucumber",350,0.75,"Fruit and veg"),
 "little_gem":("Little gem x2",200,0.85,"Fruit and veg"),
 "rocket":("Rocket 60g",60,0.85,"Fruit and veg"),
 "spinach":("Spinach 240g",240,1.10,"Fruit and veg"),
 "savoy":("Savoy cabbage",700,0.85,"Fruit and veg"),
 "beansprouts":("Beansprouts 300g",300,0.80,"Fruit and veg"),
 "green_beans":("Green beans 220g",220,0.95,"Fruit and veg"),
 "broccoli":("Broccoli",350,0.65,"Fruit and veg"),
 "carrot":("Carrots 1kg",1000,0.75,"Fruit and veg"),
 "parsnip":("Parsnips 500g",500,0.74,"Fruit and veg"),
 "swede":("Swede",800,0.62,"Fruit and veg"),
 "red_cabbage":("Red cabbage",900,0.95,"Fruit and veg"),
 "squash":("Butternut squash",1000,1.10,"Fruit and veg"),
 "sprouts":("Sprouts 500g",500,1.00,"Fruit and veg"),
}
MERGE = {"baking_potato":"potato","potato_mash":"potato"}
SHORT_LIFE = {"bread","little_gem","rocket","spinach","beansprouts","mushrooms","cucumber","green_beans","broccoli","banana","milk"}
SKIP = {"oil","olive_oil","soy_rs","gravy","chicken_roast","pork_roast","beef_roast","lamb_roast","nandos"}
XMAS_VEG = ["Carrots 1kg","Parsnips 500g","Swede","White potatoes 2kg","Sprouts 500g","Red cabbage"]
WEEKS = [("2026-12-14","2026-12-20","Mon 14 Dec","Week of Mon 14 Dec"),
         ("2026-12-21","2026-12-27","Mon 21 Dec","Week of Mon 21 Dec (Christmas)")]
have = {}
SHOP = []
for a, b, day, label in WEEKS:
    need = {}
    roasts = []
    for d in out:
        if not (a <= d["iso"] <= b): continue
        for m in d["meals"]:
            if m["name"].startswith("Roast chicken dinner"): roasts.append("chicken")
            if m["name"].startswith("Roast pork dinner"): roasts.append("pork")
            mj = m["slot"] in ("Breakfast","Dinner") or (m["slot"]=="Lunch" and d["day"] in ("Sat","Sun"))
            for w in "AC":
                for it in m[w]["items"]:
                    k = REV[it["name"]]; k = MERGE.get(k,k)
                    if k in SKIP: continue
                    need[k] = need.get(k,0) + it["g"]*(1.6 if (w=="C" and mj and k!="milk") else 1)
    items = []
    xmas = (a == "2026-12-21")
    DEAL = {"carrot":("Carrots 1kg",1000),"parsnip":("Parsnips 500g",500),"swede":("Swede",800),
            "potato":("White potatoes 2kg",2000),"sprouts":("Sprouts 500g",500),"red_cabbage":("Red cabbage",900)}
    if xmas:  # Christmas dinner veg on top of the plan: 3 people, roast potatoes, parsnips, sprouts, carrots
        for k, g in {"potato":1500,"parsnip":600,"sprouts":600,"carrot":500,"red_cabbage":300}.items(): need[k] = need.get(k,0) + g
    for k, g in need.items():
        name, pg, pr, aisle = PACKS[k]
        if xmas and k in DEAL:
            name, pg = DEAL[k]; pr = 0.08; aisle = "Christmas veg (8p with Nectar, 18 to 24 Dec)"
        if k == "chicken_breast":
            left = have.get(k,0); rest = g*1.05 - left; n2 = max(0, int(rest//2000)); r = rest - n2*2000
            n1 = 1 if 0 < r <= 1000 else 0
            if r > 1000: n2 += 1
            have[k] = left + n2*2000 + n1*1000 - g
            if n2: items.append({"aisle":"Meat","name":"Chicken breast fillets 2kg","n":n2,"price":round(n2*12.29,2)})
            if n1: items.append({"aisle":"Meat","name":"Chicken breast fillets 1kg","n":1,"price":6.69})
            continue
        left = 0 if k in SHORT_LIFE else have.get(k,0)
        n = max(0, math.ceil((g*1.05 - left)/pg))
        have[k] = left + n*pg - g
        if n: items.append({"aisle":aisle,"name":name,"n":n,"price":round(n*pr,2)})
    if "chicken" in roasts: items.append({"aisle":"Meat","name":"Medium whole chicken 1.6kg (for Sunday's roast)","n":2,"price":11.00})
    if any(m["name"].startswith("Chicken burrito bowls") for d in out if a <= d["iso"] <= b for m in d["meals"]):
        items.append({"aisle":"Fruit and veg","name":"Limes (for the pico de gallo)","n":2,"price":0.60})
        items.append({"aisle":"Fruit and veg","name":"Fresh coriander","n":1,"price":0.70})
    if "pork" in roasts: items.append({"aisle":"Meat","name":"Pork shoulder joint about 2kg (for Sunday's roast)","n":1,"price":8.70})
    notes = []
    if a == "2026-12-21":
        notes.append("The 8p Christmas veg needs your Nectar card scanned (18 to 24 Dec). It covers Christmas dinner and the rest of the week, so it's already included. The beef and lamb are already in, so no Christmas meat on here.")
        notes.append("Starter and pudding for Christmas Day aren't on the list. Add them if you're buying them in.")
    if a == "2026-12-14":
        notes.append("The pork for Monday's and Tuesday's lunches comes from Sunday 13th's roast.")
        notes.append("Chicken breast: the 640g pack is buy 2 for £8 with Nectar, which beats the 2kg pack if you only need a top-up.")
    notes.append("The church Nando's covers Aaron's Tuesday to Friday wraps. If it runs short, add a 4-pack of tuna (£2.49).")
    order = ["Meat","Fridge","Fruit and veg","Christmas veg (8p with Nectar, 18 to 24 Dec)","Bakery","Frozen","Tins and dry"]
    items.sort(key=lambda x:(order.index(x["aisle"]), x["name"]))
    SHOP.append({"id":a,"label":label,"shop":day,"items":items,"notes":notes,"total":round(sum(i["price"] for i in items),2)})
SHOP += BUDGET_SHOP
# Sun 27 Dec: out for food (set after the shopping maths so that week's list doesn't move)
d27 = next(d for d in out if d["iso"]=="2026-12-27")
d27.update(cheat=True, offplan="Out for food today, so no numbers. Back on plan tomorrow, after the shop.")
for m in d27["meals"]:
    if m["slot"]=="Dinner":
        m.update(name="Out for food", steps=[], batch=None, note="Nothing to cook tonight.")
        for w in "AC": m[w] = {"items":[],"macros":macro({})}
for w in SHOP: print(w["label"], "£%.2f"%w["total"], len(w["items"]))

json.dump({"targets":targets,"days":out,"shopping":SHOP}, open("data.json","w"), indent=1)

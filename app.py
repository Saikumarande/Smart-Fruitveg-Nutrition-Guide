from flask import Flask, render_template

app = Flask(__name__)

FRUITS = [
    {
        "name": "Apple",
        "emoji": "🍎",
        "category": "Fruit",
        "icon": "/static/images/apple.svg",
        "description": "A common fruit rich in dietary fiber and polyphenols, with notable vitamin C and potassium content.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and NIH dietary guidance for adult nutrition.",
        "nutrients": [
            {
                "name": "Fiber",
                "amount": "2.4 g",
                "daily_value": "10%",
                "detail": "Supports digestive regularity."
            },
            {
                "name": "Vitamin C",
                "amount": "4.8 mg",
                "daily_value": "5%",
                "detail": "Contributes to antioxidant defense."
            },
            {
                "name": "Potassium",
                "amount": "107 mg",
                "daily_value": "2%",
                "detail": "Helps maintain fluid and muscle balance."
            }
        ],
        "benefits": [
            "Promotes satiety",
            "Supports healthy bowel function",
            "Provides a convenient daily fruit option"
        ],
        "risks": [
            "Low intake may reduce fiber coverage",
            "May reduce antioxidant intake",
            "Less support for digestive regularity"
        ],
        "season": "Year-round",
        "best_for": "Daily wellness and snacking"
    },
    {
        "name": "Banana",
        "emoji": "🍌",
        "category": "Fruit",
        "icon": "/static/images/banana.svg",
        "description": "A widely consumed fruit with substantial potassium and useful carbohydrates for quick energy.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and WHO nutrition guidance for dietary potassium intake.",
        "nutrients": [
            {
                "name": "Potassium",
                "amount": "358 mg",
                "daily_value": "8%",
                "detail": "Supports muscle and nerve function."
            },
            {
                "name": "Vitamin B6",
                "amount": "0.4 mg",
                "daily_value": "30%",
                "detail": "Supports energy metabolism."
            },
            {
                "name": "Magnesium",
                "amount": "27 mg",
                "daily_value": "6%",
                "detail": "Contributes to muscle recovery."
            }
        ],
        "benefits": [
            "Supports energy availability",
            "Assists recovery after exertion",
            "Helpful for everyday nutrient intake"
        ],
        "risks": [
            "Low intake may reduce potassium coverage",
            "May reduce metabolic support",
            "Less support for muscle function"
        ],
        "season": "Year-round",
        "best_for": "Energy support and daily nutrition"
    },
    {
        "name": "Mango",
        "emoji": "🥭",
        "category": "Fruit",
        "icon": "/static/images/mango.svg",
        "description": "A tropical fruit with meaningful vitamin C and provitamin A contribution, plus fiber.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and clinical nutrition guidance for vitamin A and vitamin C intake.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "36.4 mg",
                "daily_value": "40%",
                "detail": "Supports immune function."
            },
            {
                "name": "Vitamin A",
                "amount": "54 mcg",
                "daily_value": "6%",
                "detail": "Supports vision and epithelial health."
            },
            {
                "name": "Fiber",
                "amount": "1.6 g",
                "daily_value": "6%",
                "detail": "Supports digestive comfort."
            }
        ],
        "benefits": [
            "Supports vision",
            "Adds antioxidant coverage",
            "Contributes to immune resilience"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower antioxidant intake",
            "Less support for digestive regularity"
        ],
        "season": "Summer",
        "best_for": "Immune and eye support"
    },
    {
        "name": "Orange",
        "emoji": "🍊",
        "category": "Fruit",
        "icon": "/static/images/orange.svg",
        "description": "A citrus fruit recognized for its high vitamin C density and useful folate contribution.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and dietary recommendations for vitamin C and folate.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "53.2 mg",
                "daily_value": "59%",
                "detail": "Provides strong immune support."
            },
            {
                "name": "Folate",
                "amount": "30 mcg",
                "daily_value": "8%",
                "detail": "Supports healthy blood cell formation."
            },
            {
                "name": "Potassium",
                "amount": "181 mg",
                "daily_value": "4%",
                "detail": "Supports hydration-related balance."
            }
        ],
        "benefits": [
            "Supports immune defense",
            "Promotes healthy blood cell formation",
            "Useful during colder seasons"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower folate intake",
            "Less support for daily immune resilience"
        ],
        "season": "Winter",
        "best_for": "Cold season wellness"
    },
    {
        "name": "Apricots",
        "emoji": "🍑",
        "category": "Fruit",
        "icon": "/static/images/apricots.svg",
        "description": "A stone fruit with notable vitamin A, potassium, and fiber contribution, reflecting the mineral-rich fruit profile described by Lenntech.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral content tables, USDA FoodData Central, and guidance on carotenoids and potassium.",
        "nutrients": [
            {
                "name": "Potassium",
                "amount": "283 mg",
                "daily_value": "6%",
                "detail": "Supports fluid and muscle balance."
            },
            {
                "name": "Vitamin A",
                "amount": "96 mcg",
                "daily_value": "11%",
                "detail": "Supports vision and tissue health."
            },
            {
                "name": "Fiber",
                "amount": "2.0 g",
                "daily_value": "7%",
                "detail": "Supports digestive regularity."
            }
        ],
        "benefits": [
            "Supports visual health",
            "Adds potassium to daily intake",
            "Contributes to regular digestion"
        ],
        "risks": [
            "Low intake may reduce vitamin A coverage",
            "May lower potassium intake",
            "Less support for digestive regularity"
        ],
        "season": "Summer",
        "best_for": "Seasonal wellness and antioxidant intake"
    },
    {
        "name": "Blackberries",
        "emoji": "🫐",
        "category": "Fruit",
        "icon": "/static/images/blackberries.svg",
        "description": "A small berry rich in fiber and polyphenols, with useful minerals and a strong nutrient density profile.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and nutrition research on berries and antioxidant intake.",
        "nutrients": [
            {
                "name": "Fiber",
                "amount": "5.3 g",
                "daily_value": "19%",
                "detail": "Supports bowel regularity."
            },
            {
                "name": "Vitamin C",
                "amount": "21 mg",
                "daily_value": "23%",
                "detail": "Supports antioxidant defense."
            },
            {
                "name": "Manganese",
                "amount": "2.0 mg",
                "daily_value": "87%",
                "detail": "Supports metabolic processes."
            }
        ],
        "benefits": [
            "Supports digestive health",
            "Adds antioxidant coverage",
            "Useful for regular snacking"
        ],
        "risks": [
            "Low intake may reduce fiber coverage",
            "May lower polyphenol intake",
            "Less support for antioxidant resilience"
        ],
        "season": "Summer",
        "best_for": "Daily antioxidant support"
    },
    {
        "name": "Cherries",
        "emoji": "🍒",
        "category": "Fruit",
        "icon": "/static/images/cherries.svg",
        "description": "A sweet stone fruit with useful vitamin C and potassium, often valued for seasonal variety and flavor.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral content tables and USDA FoodData Central for fruit micronutrients.",
        "nutrients": [
            {
                "name": "Potassium",
                "amount": "222 mg",
                "daily_value": "5%",
                "detail": "Supports fluid and muscle balance."
            },
            {
                "name": "Vitamin C",
                "amount": "7 mg",
                "daily_value": "8%",
                "detail": "Adds antioxidant support."
            },
            {
                "name": "Fiber",
                "amount": "1.6 g",
                "daily_value": "6%",
                "detail": "Supports digestive comfort."
            }
        ],
        "benefits": [
            "Adds seasonal variety",
            "Supports hydration balance",
            "Provides accessible fruit nutrition"
        ],
        "risks": [
            "Low intake may reduce potassium coverage",
            "May lower antioxidant intake",
            "Less support for digestive regularity"
        ],
        "season": "Summer",
        "best_for": "Seasonal snacking and recovery"
    },
    {
        "name": "Grapefruit",
        "emoji": "🍊",
        "category": "Fruit",
        "icon": "/static/images/grapefruit.svg",
        "description": "A citrus fruit with notable vitamin C and useful minerals that fit well into a balanced daily pattern.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral content tables and dietary guidance for citrus fruit intake.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "33 mg",
                "daily_value": "37%",
                "detail": "Supports immunity and antioxidant defenses."
            },
            {
                "name": "Potassium",
                "amount": "165 mg",
                "daily_value": "4%",
                "detail": "Supports hydration balance."
            },
            {
                "name": "Fiber",
                "amount": "1.1 g",
                "daily_value": "4%",
                "detail": "Supports digestive comfort."
            }
        ],
        "benefits": [
            "Supports immune resilience",
            "Adds hydration-friendly minerals",
            "Useful as a breakfast fruit"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower potassium intake",
            "Less support for digestive comfort"
        ],
        "season": "Winter",
        "best_for": "Morning wellness support"
    },
    {
        "name": "Grapes",
        "emoji": "🍇",
        "category": "Fruit",
        "icon": "/static/images/grapes.svg",
        "description": "A widely consumed fruit with useful potassium and antioxidants, often used for convenient daily nutrition.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and US nutrition guidance for fruit intake.",
        "nutrients": [
            {
                "name": "Potassium",
                "amount": "203 mg",
                "daily_value": "4%",
                "detail": "Supports muscle and fluid balance."
            },
            {
                "name": "Vitamin C",
                "amount": "3.2 mg",
                "daily_value": "4%",
                "detail": "Adds antioxidant support."
            },
            {
                "name": "Fiber",
                "amount": "0.9 g",
                "daily_value": "3%",
                "detail": "Supports digestive comfort."
            }
        ],
        "benefits": [
            "Supports everyday fruit variety",
            "Adds simple carbohydrate energy",
            "Useful for light snacking"
        ],
        "risks": [
            "Low intake may reduce potassium coverage",
            "May lower antioxidant intake",
            "Less support for digestive comfort"
        ],
        "season": "Summer",
        "best_for": "Convenient snacking"
    },
    {
        "name": "Kiwi",
        "emoji": "🥝",
        "category": "Fruit",
        "icon": "/static/images/kiwi.svg",
        "description": "A nutrient-dense fruit with useful vitamin C, fiber, and potassium content.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral content tables and nutrition evidence for vitamin C and fiber.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "92.7 mg",
                "daily_value": "103%",
                "detail": "Provides strong immune support."
            },
            {
                "name": "Fiber",
                "amount": "3.0 g",
                "daily_value": "11%",
                "detail": "Supports digestive regularity."
            },
            {
                "name": "Potassium",
                "amount": "326 mg",
                "daily_value": "7%",
                "detail": "Supports electrolyte balance."
            }
        ],
        "benefits": [
            "Supports immune resilience",
            "Promotes digestive regularity",
            "Adds nutrient density to meals"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower fiber intake",
            "Less support for electrolyte balance"
        ],
        "season": "Winter",
        "best_for": "Immune support and daily vitality"
    },
    {
        "name": "Lemon",
        "emoji": "🍋",
        "category": "Fruit",
        "icon": "/static/images/lemon.svg",
        "description": "A bright citrus fruit used widely for flavor and vitamin C contribution, with mineral relevance in daily diets.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral content tables and citrus nutrition guidance.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "53 mg",
                "daily_value": "59%",
                "detail": "Supports antioxidant defense."
            },
            {
                "name": "Potassium",
                "amount": "138 mg",
                "daily_value": "3%",
                "detail": "Supports fluid balance."
            },
            {
                "name": "Fiber",
                "amount": "2.8 g",
                "daily_value": "10%",
                "detail": "Supports digestion."
            }
        ],
        "benefits": [
            "Adds flavor and vitamin C",
            "Supports hydration balance",
            "Useful in meals and drinks"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower potassium intake",
            "Less support for digestive comfort"
        ],
        "season": "Winter",
        "best_for": "Flavorful nutrient support"
    },
]

VEGETABLES = [
    {
        "name": "Spinach",
        "emoji": "🥬",
        "category": "Vegetable",
        "icon": "/static/images/spinach.svg",
        "description": "A leafy green vegetable valued for iron, folate, and vitamin K content.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and evidence-based guidance for iron and folate intake.",
        "nutrients": [
            {
                "name": "Iron",
                "amount": "2.7 mg",
                "daily_value": "15%",
                "detail": "Supports oxygen transport in blood."
            },
            {
                "name": "Folate",
                "amount": "194 mcg",
                "daily_value": "49%",
                "detail": "Supports cellular growth and function."
            },
            {
                "name": "Vitamin K",
                "amount": "482.9 mcg",
                "daily_value": "402%",
                "detail": "Supports bone and coagulation health."
            }
        ],
        "benefits": [
            "Supports blood health",
            "Contributes to bone health",
            "Adds important micronutrients to daily meals"
        ],
        "risks": [
            "Low intake may reduce iron coverage",
            "May reduce folate intake",
            "Less support for bone-related nutrients"
        ],
        "season": "Winter",
        "best_for": "Blood health and daily greens"
    },
    {
        "name": "Carrot",
        "emoji": "🥕",
        "category": "Vegetable",
        "icon": "/static/images/carrot.svg",
        "description": "A root vegetable with notable beta-carotene, fiber, and potassium content.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and vitamin A-related dietary guidance.",
        "nutrients": [
            {
                "name": "Beta-carotene",
                "amount": "8355 mcg",
                "daily_value": "93%",
                "detail": "Supports vision and skin health."
            },
            {
                "name": "Fiber",
                "amount": "2.8 g",
                "daily_value": "10%",
                "detail": "Promotes digestive comfort."
            },
            {
                "name": "Potassium",
                "amount": "320 mg",
                "daily_value": "7%",
                "detail": "Supports fluid balance."
            }
        ],
        "benefits": [
            "Supports vision",
            "Provides antioxidant coverage",
            "Useful for regular digestion"
        ],
        "risks": [
            "Low intake may reduce beta-carotene coverage",
            "May reduce digestive fiber intake",
            "Less support for eye and skin nutrition"
        ],
        "season": "Winter",
        "best_for": "Eye care and digestive health"
    },
    {
        "name": "Broccoli",
        "emoji": "🥦",
        "category": "Vegetable",
        "icon": "/static/images/broccoli.svg",
        "description": "A cruciferous vegetable with strong vitamin C and fiber contribution.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and nutrition guidance for cruciferous vegetables.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "89.2 mg",
                "daily_value": "99%",
                "detail": "Provides strong immune support."
            },
            {
                "name": "Fiber",
                "amount": "2.6 g",
                "daily_value": "9%",
                "detail": "Supports digestive health."
            },
            {
                "name": "Calcium",
                "amount": "47 mg",
                "daily_value": "5%",
                "detail": "Adds support for bone health."
            }
        ],
        "benefits": [
            "Supports immunity",
            "Contributes to bone health",
            "Promotes digestive wellness"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May reduce fiber intake",
            "Less support for bone-related nutrients"
        ],
        "season": "Winter",
        "best_for": "Long-term health maintenance"
    },
    {
        "name": "Tomato",
        "emoji": "🍅",
        "category": "Vegetable",
        "icon": "/static/images/tomato.svg",
        "description": "A widely used vegetable rich in lycopene and vitamin C, with useful potassium content.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: USDA FoodData Central and research on lycopene and cardiovascular nutrition.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "13.7 mg",
                "daily_value": "15%",
                "detail": "Supports antioxidant defense."
            },
            {
                "name": "Potassium",
                "amount": "237 mg",
                "daily_value": "5%",
                "detail": "Supports electrolyte balance."
            },
            {
                "name": "Lycopene",
                "amount": "2573 mcg",
                "daily_value": "N/A",
                "detail": "Linked to antioxidant activity and heart health support."
            }
        ],
        "benefits": [
            "Supports heart wellness",
            "Provides antioxidant support",
            "Adds hydration-friendly nutrition"
        ],
        "risks": [
            "Low intake may reduce antioxidant support",
            "May reduce potassium intake",
            "Less support for heart-related nutrition"
        ],
        "season": "Summer",
        "best_for": "Heart support and antioxidant intake"
    },
    {
        "name": "Asparagus",
        "emoji": "🌿",
        "category": "Vegetable",
        "icon": "/static/images/asparagus.svg",
        "description": "A spring vegetable valued for folate, fiber, and a broad mineral profile that pairs well with balanced eating.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and USDA FoodData Central for folate and fiber context.",
        "nutrients": [
            {
                "name": "Folate",
                "amount": "52 mcg",
                "daily_value": "13%",
                "detail": "Supports cellular growth and function."
            },
            {
                "name": "Fiber",
                "amount": "2.1 g",
                "daily_value": "8%",
                "detail": "Supports digestive comfort."
            },
            {
                "name": "Vitamin K",
                "amount": "41 mcg",
                "daily_value": "34%",
                "detail": "Supports bone and coagulation health."
            }
        ],
        "benefits": [
            "Supports seasonal meal variety",
            "Adds folate to the diet",
            "Promotes digestive comfort"
        ],
        "risks": [
            "Low intake may reduce folate coverage",
            "May lower fiber intake",
            "Less support for bone-related nutrients"
        ],
        "season": "Spring",
        "best_for": "Spring nutrition variety"
    },
    {
        "name": "Beetroot",
        "emoji": "🥕",
        "category": "Vegetable",
        "icon": "/static/images/beetroot.svg",
        "description": "A root vegetable appreciated for dietary nitrate, fiber, and minerals that support overall vitality.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and nutrition research on beetroot and nitrate intake.",
        "nutrients": [
            {
                "name": "Fiber",
                "amount": "2.8 g",
                "daily_value": "10%",
                "detail": "Supports digestion."
            },
            {
                "name": "Folate",
                "amount": "109 mcg",
                "daily_value": "27%",
                "detail": "Supports red blood cell formation."
            },
            {
                "name": "Potassium",
                "amount": "325 mg",
                "daily_value": "7%",
                "detail": "Supports fluid balance."
            }
        ],
        "benefits": [
            "Supports blood vessel health",
            "Adds fiber to meals",
            "Contributes to iron-related nutrition"
        ],
        "risks": [
            "Low intake may reduce fiber coverage",
            "May lower folate intake",
            "Less support for fluid balance"
        ],
        "season": "Autumn",
        "best_for": "Circulatory and recovery support"
    },
    {
        "name": "Cabbage",
        "emoji": "🥬",
        "category": "Vegetable",
        "icon": "/static/images/cabbage.svg",
        "description": "A cruciferous staple with useful fiber and vitamin C content and solid everyday nutritional value.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and USDA FoodData Central for cabbage nutrition.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "36.6 mg",
                "daily_value": "41%",
                "detail": "Supports immune resilience."
            },
            {
                "name": "Fiber",
                "amount": "2.5 g",
                "daily_value": "9%",
                "detail": "Supports digestion."
            },
            {
                "name": "Folate",
                "amount": "43 mcg",
                "daily_value": "11%",
                "detail": "Supports cell function."
            }
        ],
        "benefits": [
            "Adds immune-supporting nutrients",
            "Supports digestive health",
            "Useful in everyday meals"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower fiber intake",
            "Less support for cellular nutrition"
        ],
        "season": "Winter",
        "best_for": "Everyday meal nutrition"
    },
    {
        "name": "Cauliflower",
        "emoji": "🥦",
        "category": "Vegetable",
        "icon": "/static/images/cauliflower.svg",
        "description": "A brassica vegetable with useful fiber, vitamin C, and minerals that support balanced diets.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and nutrition guidance for cruciferous vegetables.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "48.2 mg",
                "daily_value": "54%",
                "detail": "Supports antioxidant defense."
            },
            {
                "name": "Fiber",
                "amount": "2.0 g",
                "daily_value": "7%",
                "detail": "Supports digestion."
            },
            {
                "name": "Folate",
                "amount": "57 mcg",
                "daily_value": "14%",
                "detail": "Supports healthy cell function."
            }
        ],
        "benefits": [
            "Supports antioxidant intake",
            "Adds variety to vegetables",
            "Promotes regular digestion"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower fiber intake",
            "Less support for cell function"
        ],
        "season": "Winter",
        "best_for": "Antioxidant and digestive support"
    },
    {
        "name": "Celery",
        "emoji": "🌿",
        "category": "Vegetable",
        "icon": "/static/images/celery.svg",
        "description": "A hydrating vegetable valued for fiber and key minerals, often included for crunch and nutrition.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and hydration-related nutrition guidance.",
        "nutrients": [
            {
                "name": "Fiber",
                "amount": "1.6 g",
                "daily_value": "6%",
                "detail": "Supports digestive comfort."
            },
            {
                "name": "Potassium",
                "amount": "260 mg",
                "daily_value": "6%",
                "detail": "Supports fluid balance."
            },
            {
                "name": "Vitamin K",
                "amount": "29 mcg",
                "daily_value": "24%",
                "detail": "Supports bone health."
            }
        ],
        "benefits": [
            "Supports hydration and balance",
            "Adds fiber to meals",
            "Useful for everyday snacks"
        ],
        "risks": [
            "Low intake may reduce potassium coverage",
            "May lower fiber intake",
            "Less support for hydration balance"
        ],
        "season": "Spring",
        "best_for": "Hydration and crunch nutrition"
    },
    {
        "name": "Cucumber",
        "emoji": "🥒",
        "category": "Vegetable",
        "icon": "/static/images/cucumber.svg",
        "description": "A hydrating vegetable with useful minerals and a light nutrient contribution for warm-weather meals.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and hydration and micronutrient guidance.",
        "nutrients": [
            {
                "name": "Potassium",
                "amount": "147 mg",
                "daily_value": "3%",
                "detail": "Supports fluid balance."
            },
            {
                "name": "Vitamin K",
                "amount": "16.4 mcg",
                "daily_value": "14%",
                "detail": "Supports bone health."
            },
            {
                "name": "Fiber",
                "amount": "0.5 g",
                "daily_value": "2%",
                "detail": "Supports simple digestive comfort."
            }
        ],
        "benefits": [
            "Supports hydration",
            "Adds light nutrition",
            "Useful in warm-weather meals"
        ],
        "risks": [
            "Low intake may reduce potassium coverage",
            "May lower overall micronutrient intake",
            "Less support for hydration-related balance"
        ],
        "season": "Summer",
        "best_for": "Hydration support"
    },
    {
        "name": "Eggplant",
        "emoji": "🍆",
        "category": "Vegetable",
        "icon": "/static/images/eggplant.svg",
        "description": "A Mediterranean vegetable known for fiber and useful minerals, fitting well into diverse meal patterns.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and dietary guidance for plant-based meals.",
        "nutrients": [
            {
                "name": "Fiber",
                "amount": "3.0 g",
                "daily_value": "11%",
                "detail": "Supports digestive comfort."
            },
            {
                "name": "Potassium",
                "amount": "229 mg",
                "daily_value": "5%",
                "detail": "Supports fluid balance."
            },
            {
                "name": "Manganese",
                "amount": "0.3 mg",
                "daily_value": "13%",
                "detail": "Supports metabolism."
            }
        ],
        "benefits": [
            "Adds fiber to meals",
            "Contributes to mineral intake",
            "Useful for diverse recipes"
        ],
        "risks": [
            "Low intake may reduce fiber coverage",
            "May lower potassium intake",
            "Less support for metabolic micronutrients"
        ],
        "season": "Summer",
        "best_for": "Balanced meal planning"
    },
    {
        "name": "Leek",
        "emoji": "🧅",
        "category": "Vegetable",
        "icon": "/static/images/leek.svg",
        "description": "A flavorful vegetable with fiber, folate, and minerals that support varied diets.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and USDA FoodData Central for allium vegetables.",
        "nutrients": [
            {
                "name": "Fiber",
                "amount": "1.8 g",
                "daily_value": "6%",
                "detail": "Supports digestive comfort."
            },
            {
                "name": "Folate",
                "amount": "64 mcg",
                "daily_value": "16%",
                "detail": "Supports cell function."
            },
            {
                "name": "Vitamin K",
                "amount": "47 mcg",
                "daily_value": "39%",
                "detail": "Supports bone and clotting health."
            }
        ],
        "benefits": [
            "Adds flavor and nourishment",
            "Supports digestive health",
            "Contributes to micronutrient variety"
        ],
        "risks": [
            "Low intake may reduce folate coverage",
            "May lower fiber intake",
            "Less support for bone-related nutrients"
        ],
        "season": "Winter",
        "best_for": "Flavorful daily nutrition"
    },
    {
        "name": "Lettuce",
        "emoji": "🥗",
        "category": "Vegetable",
        "icon": "/static/images/lettuce.svg",
        "description": "A leafy salad vegetable that adds folate, vitamin K, and a gentle nutrient contribution to everyday meals.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and dietary guidance for leafy greens.",
        "nutrients": [
            {
                "name": "Vitamin K",
                "amount": "102.3 mcg",
                "daily_value": "85%",
                "detail": "Supports bone and coagulation health."
            },
            {
                "name": "Folate",
                "amount": "38 mcg",
                "daily_value": "10%",
                "detail": "Supports healthy cell function."
            },
            {
                "name": "Fiber",
                "amount": "1.2 g",
                "daily_value": "4%",
                "detail": "Supports digestive comfort."
            }
        ],
        "benefits": [
            "Adds salad-based nutrition",
            "Promotes bone-related nutrients",
            "Easy to include daily"
        ],
        "risks": [
            "Low intake may reduce vitamin K coverage",
            "May lower folate intake",
            "Less support for digestive comfort"
        ],
        "season": "Year-round",
        "best_for": "Everyday salad nutrition"
    },
    {
        "name": "Peas",
        "emoji": "🫛",
        "category": "Vegetable",
        "icon": "/static/images/peas.svg",
        "description": "A legume vegetable that contributes fiber, folate, and protein-supporting nutrients to meals.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and USDA guidance for legumes and vegetables.",
        "nutrients": [
            {
                "name": "Fiber",
                "amount": "5.7 g",
                "daily_value": "20%",
                "detail": "Supports digestive regularity."
            },
            {
                "name": "Folate",
                "amount": "65 mcg",
                "daily_value": "16%",
                "detail": "Supports cellular health."
            },
            {
                "name": "Vitamin C",
                "amount": "40 mg",
                "daily_value": "44%",
                "detail": "Supports antioxidant defenses."
            }
        ],
        "benefits": [
            "Supports satiety",
            "Adds fiber and folate",
            "Useful in soups and sides"
        ],
        "risks": [
            "Low intake may reduce fiber coverage",
            "May lower folate intake",
            "Less support for antioxidant intake"
        ],
        "season": "Spring",
        "best_for": "Protein-supporting vegetable nutrition"
    },
    {
        "name": "Pepper",
        "emoji": "🌶️",
        "category": "Vegetable",
        "icon": "/static/images/pepper.svg",
        "description": "A colorful vegetable with vitamin C and useful micronutrient content that helps diversify meals.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and nutrition research on peppers and vitamin C.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "80.4 mg",
                "daily_value": "89%",
                "detail": "Supports immune resilience."
            },
            {
                "name": "Vitamin A",
                "amount": "370 mcg",
                "daily_value": "41%",
                "detail": "Supports vision and tissue health."
            },
            {
                "name": "Fiber",
                "amount": "2.1 g",
                "daily_value": "8%",
                "detail": "Supports digestive comfort."
            }
        ],
        "benefits": [
            "Provides strong antioxidant coverage",
            "Supports variety in meals",
            "Adds color and nutrition"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower vitamin A intake",
            "Less support for digestive comfort"
        ],
        "season": "Summer",
        "best_for": "Colorful nutrient support"
    },
    {
        "name": "Potato",
        "emoji": "🥔",
        "category": "Vegetable",
        "icon": "/static/images/potato.svg",
        "description": "A staple vegetable with useful potassium and carbohydrates that contribute to everyday energy needs.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and dietary guidance for staple vegetables.",
        "nutrients": [
            {
                "name": "Potassium",
                "amount": "425 mg",
                "daily_value": "9%",
                "detail": "Supports fluid balance."
            },
            {
                "name": "Fiber",
                "amount": "2.2 g",
                "daily_value": "8%",
                "detail": "Supports digestive comfort."
            },
            {
                "name": "Vitamin C",
                "amount": "19.7 mg",
                "daily_value": "22%",
                "detail": "Supports antioxidant defense."
            }
        ],
        "benefits": [
            "Supports everyday energy intake",
            "Adds potassium to the diet",
            "Useful as a staple food"
        ],
        "risks": [
            "Low intake may reduce potassium coverage",
            "May lower fiber intake",
            "Less support for nutrient diversity"
        ],
        "season": "Year-round",
        "best_for": "Staple meal nutrition"
    },
    {
        "name": "Pumpkin",
        "emoji": "🎃",
        "category": "Vegetable",
        "icon": "/static/images/pumpkin.svg",
        "description": "A nutrient-dense squash with vitamin A, fiber, and minerals that support seasonal eating patterns.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and nutrition research on squash and carotenoids.",
        "nutrients": [
            {
                "name": "Vitamin A",
                "amount": "426 mcg",
                "daily_value": "47%",
                "detail": "Supports vision and tissue health."
            },
            {
                "name": "Fiber",
                "amount": "0.5 g",
                "daily_value": "2%",
                "detail": "Supports digestion."
            },
            {
                "name": "Potassium",
                "amount": "340 mg",
                "daily_value": "7%",
                "detail": "Supports fluid balance."
            }
        ],
        "benefits": [
            "Supports vision health",
            "Adds seasonal pumpkin nutrition",
            "Contributes to everyday variety"
        ],
        "risks": [
            "Low intake may reduce vitamin A coverage",
            "May lower potassium intake",
            "Less support for digestive comfort"
        ],
        "season": "Autumn",
        "best_for": "Seasonal nutrition support"
    },
    {
        "name": "Radish",
        "emoji": "🔴",
        "category": "Vegetable",
        "icon": "/static/images/radish.svg",
        "description": "A crunchy root vegetable valued for vitamin C and a light mineral contribution.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and USDA FoodData Central for root vegetables.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "14.8 mg",
                "daily_value": "16%",
                "detail": "Supports antioxidant defense."
            },
            {
                "name": "Fiber",
                "amount": "1.6 g",
                "daily_value": "6%",
                "detail": "Supports digestion."
            },
            {
                "name": "Folate",
                "amount": "25 mcg",
                "daily_value": "6%",
                "detail": "Supports cell function."
            }
        ],
        "benefits": [
            "Adds crunchy variety",
            "Supports antioxidant intake",
            "Convenient for salads and sides"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower fiber intake",
            "Less support for cell function"
        ],
        "season": "Spring",
        "best_for": "Salad and side nutrition"
    },
    {
        "name": "Sweet potato",
        "emoji": "🍠",
        "category": "Vegetable",
        "icon": "/static/images/sweet-potato.svg",
        "description": "A nutritious root vegetable rich in beta-carotene, fiber, and potassium.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and nutrition guidance on carotenoids and potassium.",
        "nutrients": [
            {
                "name": "Vitamin A",
                "amount": "709 mcg",
                "daily_value": "79%",
                "detail": "Supports vision and tissue health."
            },
            {
                "name": "Fiber",
                "amount": "3.0 g",
                "daily_value": "11%",
                "detail": "Supports digestion."
            },
            {
                "name": "Potassium",
                "amount": "337 mg",
                "daily_value": "7%",
                "detail": "Supports fluid balance."
            }
        ],
        "benefits": [
            "Supports vision and stamina",
            "Adds fiber to meals",
            "Useful in balanced diets"
        ],
        "risks": [
            "Low intake may reduce vitamin A coverage",
            "May lower fiber intake",
            "Less support for fluid balance"
        ],
        "season": "Autumn",
        "best_for": "Comfort-food nutrition"
    },
    {
        "name": "Zucchini",
        "emoji": "🥒",
        "category": "Vegetable",
        "icon": "/static/images/zucchini.svg",
        "description": "A tender squash vegetable with mild flavor, useful minerals, and a flexible role in everyday meals.",
        "serving": "Per 100 g edible portion",
        "reference": "Reference basis: Lenntech mineral tables and USDA guidance for summer squash nutrition.",
        "nutrients": [
            {
                "name": "Vitamin C",
                "amount": "17.9 mg",
                "daily_value": "20%",
                "detail": "Supports antioxidant defense."
            },
            {
                "name": "Potassium",
                "amount": "261 mg",
                "daily_value": "6%",
                "detail": "Supports fluid balance."
            },
            {
                "name": "Fiber",
                "amount": "1.0 g",
                "daily_value": "4%",
                "detail": "Supports digestion."
            }
        ],
        "benefits": [
            "Supports everyday vegetable variety",
            "Adds light nutrition",
            "Useful in quick meals"
        ],
        "risks": [
            "Low intake may reduce vitamin C coverage",
            "May lower potassium intake",
            "Less support for digestion"
        ],
        "season": "Summer",
        "best_for": "Flexible meal planning"
    },
]

ALL_ITEMS = FRUITS + VEGETABLES

@app.route("/")
def home():
    return render_template("index.html", fruits=FRUITS, vegetables=VEGETABLES, all_items=ALL_ITEMS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

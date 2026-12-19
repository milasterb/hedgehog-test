window.RESULTS = {
  "round": 1,
  "date": "2026-12-19",
  "prompt": "Generate an SVG of a hedgehog soldering components onto an Arduino board.",
  "runs": 3,
  "final_max_tokens": 32000,
  "criteria": [
    "Ježek",
    "Pájka",
    "Arduino",
    "Interakce",
    "Detaily",
    "Celkový dojem"
  ],
  "total_cost_usd": 10.2,
  "models": [
    {
      "id": "google/gemini-4-neon",
      "label": "Gemini 4 Neon",
      "median": 12,
      "mean": 11.67,
      "median_run": 2,
      "attempts": [
        {
          "run": 1,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 22827,
          "max_tokens": 32000,
          "seconds": 217.4,
          "cost_usd": 0.5827,
          "retried": true,
          "img": "img/google__gemini-4-neon/run1.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            1,
            2
          ],
          "score": 11,
          "note": "Ježek jde jasně poznat, krásné detaily, co se týče pájky.",
          "review_id": "J-RR7S"
        },
        {
          "run": 2,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 27242,
          "max_tokens": 32000,
          "seconds": 206.6,
          "cost_usd": 0.6489,
          "retried": true,
          "img": "img/google__gemini-4-neon/run2.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            2,
            2
          ],
          "score": 12,
          "note": "",
          "review_id": "J-HQZ3"
        },
        {
          "run": 3,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 28544,
          "max_tokens": 32000,
          "seconds": 284.0,
          "cost_usd": 0.6684,
          "retried": true,
          "img": "img/google__gemini-4-neon/run3.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            2,
            2
          ],
          "score": 12,
          "note": "Co mi zde přijde nesmyslné, je pouze obrázek na nástěnce, ale nenavazoval bych to na celkové hodnocení.",
          "review_id": "J-LMM5"
        }
      ],
      "total_cost_usd": 1.9,
      "avg_tokens": 26204,
      "criteria_avg": [
        2,
        2,
        2,
        2,
        1.67,
        2
      ],
      "rank": 1
    },
    {
      "id": "openai/gpt-6.3-astra",
      "label": "GPT-6.3 Astra",
      "median": 11,
      "mean": 11,
      "median_run": 2,
      "attempts": [
        {
          "run": 1,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 8715,
          "max_tokens": 16000,
          "seconds": 118.5,
          "cost_usd": 0.3488,
          "retried": false,
          "img": "img/openai__gpt-6.3-astra/run1.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            1,
            1
          ],
          "score": 10,
          "note": "",
          "review_id": "J-Y9BT"
        },
        {
          "run": 2,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 9874,
          "max_tokens": 16000,
          "seconds": 131.7,
          "cost_usd": 0.3951,
          "retried": false,
          "img": "img/openai__gpt-6.3-astra/run2.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            1,
            2
          ],
          "score": 11,
          "note": "",
          "review_id": "J-GUSA"
        },
        {
          "run": 3,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 9907,
          "max_tokens": 16000,
          "seconds": 132.7,
          "cost_usd": 0.3965,
          "retried": false,
          "img": "img/openai__gpt-6.3-astra/run3.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            2,
            2
          ],
          "score": 12,
          "note": "",
          "review_id": "J-Y7V3"
        }
      ],
      "total_cost_usd": 1.1404,
      "avg_tokens": 9499,
      "criteria_avg": [
        2,
        2,
        2,
        2,
        1.33,
        1.67
      ],
      "rank": 2
    },
    {
      "id": "anthropic/claude-fable-5.2",
      "label": "Claude Fable 5.2",
      "median": 10,
      "mean": 6.67,
      "median_run": 2,
      "attempts": [
        {
          "run": 1,
          "status": "no_svg",
          "finish_reason": "length",
          "completion_tokens": 32000,
          "max_tokens": 32000,
          "seconds": 379.9,
          "cost_usd": 1.9206,
          "retried": true,
          "img": null,
          "criteria": null,
          "score": 0,
          "note": "",
          "reason": "nedoběhl v limitu tokenů"
        },
        {
          "run": 2,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 30707,
          "max_tokens": 32000,
          "seconds": 341.8,
          "cost_usd": 1.8688,
          "retried": true,
          "img": "img/anthropic__claude-fable-5.2/run2.svg",
          "criteria": [
            1,
            2,
            2,
            2,
            2,
            1
          ],
          "score": 10,
          "note": "",
          "review_id": "J-XBE6"
        },
        {
          "run": 3,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 28086,
          "max_tokens": 32000,
          "seconds": 316.0,
          "cost_usd": 1.764,
          "retried": true,
          "img": "img/anthropic__claude-fable-5.2/run3.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            1,
            1
          ],
          "score": 10,
          "note": "",
          "review_id": "J-ZYN7"
        }
      ],
      "total_cost_usd": 5.5534,
      "avg_tokens": 30264,
      "criteria_avg": [
        1,
        1.33,
        1.33,
        1.33,
        1,
        0.67
      ],
      "rank": 3
    },
    {
      "id": "anthropic/claude-sonnet-5.5",
      "label": "Claude Sonnet 5.5",
      "median": 9,
      "mean": 8.67,
      "median_run": 2,
      "attempts": [
        {
          "run": 1,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 10360,
          "max_tokens": 16000,
          "seconds": 74.2,
          "cost_usd": 0.1037,
          "retried": false,
          "img": "img/anthropic__claude-sonnet-5.5/run1.svg",
          "criteria": [
            2,
            2,
            0,
            2,
            1,
            1
          ],
          "score": 8,
          "note": "Ježek je poznat krásně. Arduino jde poznat také, ale kdyby tam nebyl nápis, pro laiky by to bylo složitější, jelikož deska působí spíše jako plocha.",
          "review_id": "J-BRT7"
        },
        {
          "run": 2,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 15080,
          "max_tokens": 16000,
          "seconds": 116.1,
          "cost_usd": 0.1509,
          "retried": false,
          "img": "img/anthropic__claude-sonnet-5.5/run2.svg",
          "criteria": [
            2,
            2,
            2,
            1,
            1,
            1
          ],
          "score": 9,
          "note": "",
          "review_id": "J-K3UT"
        },
        {
          "run": 3,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 10497,
          "max_tokens": 16000,
          "seconds": 75.9,
          "cost_usd": 0.105,
          "retried": false,
          "img": "img/anthropic__claude-sonnet-5.5/run3.svg",
          "criteria": [
            2,
            2,
            2,
            1,
            1,
            1
          ],
          "score": 9,
          "note": "Pájka vypadá jako laser, skutečně je to velmi nahřátý hrot.",
          "review_id": "J-ZUQ9"
        }
      ],
      "total_cost_usd": 0.3596,
      "avg_tokens": 11979,
      "criteria_avg": [
        2,
        2,
        1.33,
        1.33,
        1,
        1
      ],
      "rank": 4
    },
    {
      "id": "anthropic/claude-opus-5.5",
      "label": "Claude Opus 5.5",
      "median": 8,
      "mean": 8.33,
      "median_run": 3,
      "attempts": [
        {
          "run": 1,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 8689,
          "max_tokens": 16000,
          "seconds": 79.6,
          "cost_usd": 0.1739,
          "retried": false,
          "img": "img/anthropic__claude-opus-5.5/run1.svg",
          "criteria": [
            2,
            2,
            1,
            1,
            0,
            1
          ],
          "score": 7,
          "note": "",
          "review_id": "J-J85M"
        },
        {
          "run": 2,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 8602,
          "max_tokens": 16000,
          "seconds": 79.8,
          "cost_usd": 0.1722,
          "retried": false,
          "img": "img/anthropic__claude-opus-5.5/run2.svg",
          "criteria": [
            2,
            2,
            2,
            2,
            1,
            1
          ],
          "score": 10,
          "note": "Ježek vypadá, že si pomáhá i zadní tlapkou.",
          "review_id": "J-2PDY"
        },
        {
          "run": 3,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 10110,
          "max_tokens": 16000,
          "seconds": 92.8,
          "cost_usd": 0.2023,
          "retried": false,
          "img": "img/anthropic__claude-opus-5.5/run3.svg",
          "criteria": [
            1,
            2,
            1,
            2,
            1,
            1
          ],
          "score": 8,
          "note": "",
          "review_id": "J-ZD65"
        }
      ],
      "total_cost_usd": 0.5484,
      "avg_tokens": 9134,
      "criteria_avg": [
        1.67,
        2,
        1.33,
        1.67,
        0.67,
        1
      ],
      "rank": 5
    },
    {
      "id": "moonshotai/kimi-k3.1-pro",
      "label": "Kimi K3.1 Pro",
      "median": 8,
      "mean": 7.67,
      "median_run": 1,
      "attempts": [
        {
          "run": 1,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 13193,
          "max_tokens": 32000,
          "seconds": 96.5,
          "cost_usd": 0.3481,
          "retried": true,
          "img": "img/moonshotai__kimi-k3.1-pro/run1.svg",
          "criteria": [
            1,
            2,
            1,
            2,
            1,
            1
          ],
          "score": 8,
          "note": "",
          "review_id": "J-QQEU"
        },
        {
          "run": 2,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 15237,
          "max_tokens": 16000,
          "seconds": 118.1,
          "cost_usd": 0.1219,
          "retried": false,
          "img": "img/moonshotai__kimi-k3.1-pro/run2.svg",
          "criteria": [
            0,
            2,
            2,
            2,
            1,
            1
          ],
          "score": 8,
          "note": "Ježek spíše vypadá jako bobr s bodlinami na zádech. Arduino je detailní a správné, pájka stejné.",
          "review_id": "J-G9MK"
        },
        {
          "run": 3,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 12943,
          "max_tokens": 16000,
          "seconds": 268.4,
          "cost_usd": 0.1491,
          "retried": false,
          "img": "img/moonshotai__kimi-k3.1-pro/run3.svg",
          "criteria": [
            1,
            2,
            2,
            1,
            0,
            1
          ],
          "score": 7,
          "note": "Rezistor spíše levituje, nenavazuje logicky na desku. Pájka sice v bodě je, ale rezistor už ne.",
          "review_id": "J-HLKP"
        }
      ],
      "total_cost_usd": 0.6191,
      "avg_tokens": 13791,
      "criteria_avg": [
        0.67,
        2,
        1.67,
        1.67,
        0.67,
        1
      ],
      "rank": 6
    },
    {
      "id": "deepseek/deepseek-v4.1-flash",
      "label": "DeepSeek V4.1 Flash",
      "median": 1,
      "mean": 2.33,
      "median_run": 1,
      "attempts": [
        {
          "run": 1,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 12536,
          "max_tokens": 16000,
          "seconds": 45.6,
          "cost_usd": 0.0079,
          "retried": false,
          "img": "img/deepseek__deepseek-v4.1-flash/run1.svg",
          "criteria": [
            0,
            0,
            1,
            0,
            0,
            0
          ],
          "score": 1,
          "note": "",
          "review_id": "J-PWVJ"
        },
        {
          "run": 2,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 13308,
          "max_tokens": 16000,
          "seconds": 48.6,
          "cost_usd": 0.008,
          "retried": false,
          "img": "img/deepseek__deepseek-v4.1-flash/run2.svg",
          "criteria": [
            0,
            1,
            0,
            0,
            0,
            0
          ],
          "score": 1,
          "note": "",
          "review_id": "J-9BRE"
        },
        {
          "run": 3,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 15248,
          "max_tokens": 16000,
          "seconds": 29.8,
          "cost_usd": 0.0183,
          "retried": false,
          "img": "img/deepseek__deepseek-v4.1-flash/run3.svg",
          "criteria": [
            1,
            0,
            0,
            2,
            1,
            1
          ],
          "score": 5,
          "note": "Nesmyslná pájka, Arduino je z půlky správné, nedodělané. Ježek je spíše vtipný, ale dá se poznat.",
          "review_id": "J-VWBQ"
        }
      ],
      "total_cost_usd": 0.0342,
      "avg_tokens": 13697,
      "criteria_avg": [
        0.33,
        0.33,
        0.33,
        0.67,
        0.33,
        0.33
      ],
      "rank": 7
    },
    {
      "id": "z-ai/glm-5.3-flash",
      "label": "GLM 5.3 Flash",
      "median": 0,
      "mean": 2,
      "median_run": 2,
      "attempts": [
        {
          "run": 1,
          "status": "ok",
          "finish_reason": "stop",
          "completion_tokens": 26930,
          "max_tokens": 32000,
          "seconds": 91.3,
          "cost_usd": 0.0103,
          "retried": true,
          "img": "img/z-ai__glm-5.3-flash/run1.svg",
          "criteria": [
            0,
            2,
            0,
            2,
            1,
            1
          ],
          "score": 6,
          "note": "",
          "review_id": "J-4XSU"
        },
        {
          "run": 2,
          "status": "no_svg",
          "finish_reason": "length",
          "completion_tokens": 32000,
          "max_tokens": 32000,
          "seconds": 306.4,
          "cost_usd": 0.0139,
          "retried": true,
          "img": null,
          "criteria": null,
          "score": 0,
          "note": "",
          "reason": "nedoběhl v limitu tokenů"
        },
        {
          "run": 3,
          "status": "no_svg",
          "finish_reason": "length",
          "completion_tokens": 32000,
          "max_tokens": 32000,
          "seconds": 184.3,
          "cost_usd": 0.02,
          "retried": true,
          "img": null,
          "criteria": null,
          "score": 0,
          "note": "",
          "reason": "nedoběhl v limitu tokenů"
        }
      ],
      "total_cost_usd": 0.0442,
      "avg_tokens": 30310,
      "criteria_avg": [
        0,
        0.67,
        0,
        0.67,
        0.33,
        0.33
      ],
      "rank": 8
    }
  ]
};

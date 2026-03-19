import json

# Your dataset (same as you created)
data = [
{
"source_url":"https://towardsdatascience.com/ai-trends-2025",
"source_type":"blog",
"author":"Towards Data Science",
"published_date":"2025-01-10",
"language":"en",
"region":"Global",
"topic_tags":["ai","technology","data science","future"],
"trust_score":0.74,
"content_chunks":[
"Artificial intelligence is expected to transform industries in 2025.",
"New machine learning models are improving automation and productivity.",
"Businesses are adopting AI systems for decision making and analytics."
]
},

{
"source_url":"https://medium.com/data-science/artificial-intelligence-in-healthcare",
"source_type":"blog",
"author":"Natassha Selvaraj",
"published_date":"2025-02-03",
"language":"en",
"region":"Global",
"topic_tags":["ai","healthcare","machine learning"],
"trust_score":0.72,
"content_chunks":[
"Artificial intelligence is playing a growing role in healthcare.",
"Machine learning algorithms help detect diseases earlier.",
"AI improves diagnosis accuracy and patient treatment planning."
]
},

{
"source_url":"https://techcrunch.com/2025/ai-startups-growth",
"source_type":"blog",
"author":"TechCrunch Staff",
"published_date":"2025-03-12",
"language":"en",
"region":"Global",
"topic_tags":["startup","technology","ai","innovation"],
"trust_score":0.76,
"content_chunks":[
"AI startups are receiving significant investment in 2025.",
"Technology innovation is driving global startup growth.",
"Artificial intelligence is becoming a key business tool."
]
},

{
"source_url":"https://youtube.com/watch?v=aircAruvnKk",
"source_type":"youtube",
"author":"3Blue1Brown",
"published_date":"2024-08-20",
"language":"en",
"region":"Global",
"topic_tags":["neural networks","ai","machine learning"],
"trust_score":0.75,
"content_chunks":[
"Neural networks are a core concept in artificial intelligence.",
"They are inspired by the structure of the human brain.",
"Neural networks allow machines to learn patterns from data."
]
},

{
"source_url":"https://youtube.com/watch?v=2ePf9rue1Ao",
"source_type":"youtube",
"author":"IBM Technology",
"published_date":"2024-11-15",
"language":"en",
"region":"Global",
"topic_tags":["ai","technology","automation"],
"trust_score":0.73,
"content_chunks":[
"Artificial intelligence systems can automate many tasks.",
"Businesses use AI for data analysis and decision making.",
"Automation improves efficiency and productivity."
]
},

{
"source_url":"https://pubmed.ncbi.nlm.nih.gov/39763580/",
"source_type":"pubmed",
"author":"M. Faiyazuddin",
"published_date":"2025",
"language":"en",
"region":"Global",
"topic_tags":["medical research","ai","healthcare"],
"trust_score":0.91,
"content_chunks":[
"Artificial intelligence is increasingly used in medical research.",
"AI helps doctors analyze complex medical data.",
"Advanced algorithms improve diagnosis and treatment planning."
]
}
]

# Save to JSON file
with open("scraped_data.json", "w") as file:
    json.dump(data, file, indent=4)

print(" Dataset created successfully!")
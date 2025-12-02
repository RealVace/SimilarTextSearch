THEORETICAL DESCRIPTION

The TF-IDF method is used to convert text into number vectors by evaluating the importance of words within documents, so words like 'are', 'is' will get a smaller value rather than more precise words like 'house', 'country'.

DATA DESCRIPTION

The text is in an (.xlsx) file named Text. The dataset is a news summary dataset but that is not important since all we need is the very article since we are simply searching for similar text based on input and that's it, so there we only need the 'text' column.

SEARCH EXAMPLES

First example.
Query: Computer science and programming.
Result: A Science Express train was flagged off by Railway Minister Suresh Prabhu on Friday on a seven-month journey that will cover 68 stations across the country to spread awareness about climate change. Named Science Express Climate Action Special, the 16-coach train is a collaborative initiative of Ministries of Railways, Environment, and Science and Technology. (Similarity score: 0.3)

Second example.
Query: The Chinese and Indian tensions
Result: Amidst ongoing tensions between India and China, a Gujarat-based firm has asked its associates and 400 dealers to stop using their Chinese phones and promised to give Made in India phones in return. The posts on Facebook by the firm asked people to fulfil their duties as Indian citizens and encourage Indian forces defending our borders by boycotting Chinese goods. (Similarity score: 0.34)

SYSTEM EXPANSION

To expand this system into a fully functional search engine, I should implement text normalization, such as stemming or lemmatization, so that different grammatical forms of the same word are treated as a single word which is very important to get better scores since now all we are doing is taking the raw text and simply comparing it to our input so the code is pretty barebones. It would also be necessary to filter out useless words, such as conjunctions or prepositions, which do not add meaning but increase computational load, (the result would still have all of the stop-words, this is simply done to optimize the search even further for better results). For something more advanced, we could use more complex models like semantic models (for example, Word2Vec or BERT) that understand word meaning and synonyms rather than just spelling. Of course we can always have a better dataset/database but that is already obvious without saying it.
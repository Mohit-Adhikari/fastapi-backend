import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
from nltk.corpus import stopwords
import contractions


stop_words = set(stopwords.words('english')) - {'not', 'no', 'never'}
lemmatizer = WordNetLemmatizer()
def get_wordnet_pos(word):
    """Map POS tag to first character lemmatize() accepts"""
    tag = nltk.pos_tag([word])[0][1][0].upper()
    tag_dict = {"J": wordnet.ADJ,
                "N": wordnet.NOUN,
                "V": wordnet.VERB,
                "R": wordnet.ADV}
    return tag_dict.get(tag, wordnet.NOUN)
 # Default to noun
def preprocess_pipeline(text:str):
    text=text.lower()
    text=re.sub(r'http\S+|www\S+','', text)
    text=re.sub(r'\S+@\S+','', text)
    text=text.strip()
    text=re.sub(r'[^\w\s!?]','',text)
    text=contractions.fix(text)
    tokens=text.split()    
    tokens=[w for w in tokens if w not in stop_words]
    tokens=[lemmatizer.lemmatize(w, get_wordnet_pos(w)) for w in tokens]
    return " ".join(tokens)
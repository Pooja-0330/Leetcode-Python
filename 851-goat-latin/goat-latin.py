class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        vowel='aeiouAEIOU'
        res=[]
        for i,word in enumerate(sentence.split(),start=1):
            if word[0] not in vowel:
                word=word[1:]+word[0]
            word+="ma"+("a"*i)
            res.append(word)
        return " ".join(res)
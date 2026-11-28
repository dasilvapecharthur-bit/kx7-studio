TXT = """[s01]In my town, one day a year, everybody can hear your thoughts. [s02]Out loud.
[s03]We call it Thinking Day. [s04]And everybody hates it.
[s05]At breakfast, my dad smiled at my mom and said: "Delicious pancakes, honey." [s06]And his brain said: "These taste like a wet shoe."
[s07]My mom smiled back. [s08]Her brain said: "I bought them at the gas station."
[s09]My name is Otto, and today I had one rule. [s10]Think about nothing. [s11]Nothing at all.
[s12]At the market, the baker shouted: "Fresh bread! Only two dollars!" [s13]His brain said: "It's from last Tuesday."
[s14]Mrs. Pepper said: "What a lovely sweater, Otto." [s15]Her brain said: "He looks like a cucumber with glasses."
[s16]Little Timmy walked past, [s17]and his brain screamed: "I know where Dad hides the cookies!" [s18]Fifty kids followed him home.
[s19]Then the judge walked into the square. [s20]Everybody went quiet. [s21]The judge is the most serious man in town.
[s22]And his brain said: [s23]"Ba ba banana. Ba ba banana." [s24]Over and over. For six hours.
[s25]By noon, the whole town was chaos. [s26]Friends fighting. [s27]Couples breaking up. [s28]A man proposed to his girlfriend, and her brain just said: "Who is this guy?"
[s29]But me? [s30]I was perfect. [s31]I thought about nothing. [s32]Empty. Like a white wall.
[s33]People started following me. [s34]"Otto is the only honest man in town!" [s35]"Otto has a pure mind!" [s36]They lifted me onto the fountain. They wanted me to be mayor.
[s37]And I stood there, smiling, thinking about absolutely nothing.
[s38]At midnight, the clock rang. [s39]Thinking Day was over. [s40]Finally, I could think again.
[s41]And my very first thought was: [s42]"Wow. I can't believe they bought it."
[s43]Then I heard a tiny voice behind me. [s44]It was Timmy. [s45]"Otto... that clock is one minute early."
[s46]The whole town turned around. [s47]And my brain said: [s48]"Ba ba banana." """
import re
PLAIN = re.sub(r'\[s\d+\]', '', TXT).strip()
if __name__ == '__main__':
    print(PLAIN); print(len(PLAIN.split()), 'words')

TXT = """[s01]In my town, every time you do something bad, a star appears above your head. [s02]One star, and the police watch you. [s03]Five stars, and the helicopters come.
[s04]Mr. Bob forgot to pay for a chewing gum. [s05]Two stars. [s06]He's still running.
[s07]Mrs. Pepper parked on a flower. Three stars. [s08]She says it was worth it.
[s09]And the judge? [s10]The judge has zero stars. [s12]Every Sunday, he gives a speech on the fountain: [s13]"A good citizen never gets a star."
[s14]My name is Otto. I'm eleven. [s15]And I have zero stars too. [s16]Not because I'm perfect. Because I'm scared of everything.
[s17]At school, they call me "Zero Star Otto."
[s18]And then there's Timmy. [s19]Timmy is six. He has four stars. [s20]Nobody knows what he did.
[s21]One night, I couldn't sleep. [s22]I looked out my window, and I saw the judge [s23]climbing into the bakery... through the window. [s24]He came out with forty cookies. [s25]And above his head? Nothing. Zero stars.
[s26]The next night, he stole the mayor's bike. Zero stars. [s27]Then a whole cake from Mrs. Pepper's porch. Zero stars.
[s28]That's when I saw it. [s29]Under his hat, the judge was hiding a tiny golden umbrella. [s30]Every star that fell on him just slid right off.
[s31]If I told anyone, nobody would believe Zero Star Otto. [s32]So I made a plan.
[s33]Sunday. The whole town at the fountain. [s34]The judge climbed up, smiling: [s35]"A good citizen never gets a star."
[s36]To reach his hat, I had to climb the fountain. [s37]And climbing the fountain is illegal.
[s38]I took a deep breath. And I climbed. [s39]One star. My first star ever. [s40]Everybody gasped.
[s41]Two stars. Three. Sirens. [s42]Four. Helicopters. [s43]I grabbed the judge's hat, [s44]and I pulled out the golden umbrella.
[s45]Thirty years of hidden stars came down at once. [s46]Ten. Fifty. Two hundred stars. [s47]The whole sky turned gold.
[s48]The judge ran. [s49]He's still running. Mr. Bob waves at him sometimes.
[s50]That night, they gave me a medal. [s51]My stars were gone. Zero Star Otto again. [s52]But this time, everybody was clapping.
[s53]Then Timmy walked up to me. [s54]He picked up the golden umbrella, [s55]opened it over his head, [s56]and his four stars slid right off. [s57]"Thanks, Otto."
[s58]I still don't know what Timmy did. [s59]But if you ever visit my town, [s60]and you see a little kid with an umbrella on a sunny day... run."""
import re
PLAIN = re.sub(r'\[s\d+\]', '', TXT).strip()
if __name__ == '__main__':
    print(PLAIN); n=len(PLAIN.split()); print(n, 'words', round(n/2.7), 's @2.7wps')

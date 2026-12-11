from itertools import permutations
import time
import machine
import threading

test = "The quick brown fox jumps over the lazy dog"

test = "OPCILLAZFXLQTDNLGGLEKDIZOKQKGXIEZKD"

roaters = [machine.ROTOR_I, machine.ROTOR_II, machine.ROTOR_III, machine.ROTOR_IV, machine.ROTOR_V]

roatersTestCases = list(permutations(roaters, 3))

scorer = {'THE': 3, 'BE': 2, 'TO': 2, 'OF': 2, 'AND': 3, 'IN': 2, 'THAT': 4, 'HAVE': 4, 'IT': 2, 'FOR': 3, 'NOT': 3, 'ON': 2, 'WITH': 4, 'HE': 2, 'AS': 2, 'YOU': 3, 'DO': 2, 'AT': 2, 'THIS': 4, 'BUT': 3, 'HIS': 3, 'BY': 2, 'FROM': 4, 'THEY': 4, 'WE': 2, 'SAY': 3, 'HER': 3, 'SHE': 3, 'OR': 2, 'AN': 2, 'WILL': 4, 'MY': 2, 'ONE': 3, 'ALL': 3, 'WOULD': 5, 'THERE': 5, 'THEIR': 5, 'WHAT': 4, 'SO': 2, 'UP': 2, 'OUT': 3, 'IF': 2, 'ABOUT': 5, 'WHO': 3, 'GET': 3, 'WHICH': 5, 'GO': 2, 'ME': 2, 'WHEN': 4, 'MAKE': 4, 'CAN': 3, 'LIKE': 4, 'TIME': 4, 'NO': 2, 'JUST': 4, 'HIM': 3, 'KNOW': 4, 'TAKE': 4, 'PEOPLE': 6, 'INTO': 4, 'YEAR': 4, 'YOUR': 4, 'GOOD': 4, 'SOME': 4, 'COULD': 5, 'THEM': 4, 'SEE': 3, 'OTHER': 5, 'THAN': 4, 'THEN': 4, 'NOW': 3, 'LOOK': 4, 'ONLY': 4, 'COME': 4, 'ITS': 3, 'OVER': 4, 'THINK': 5, 'ALSO': 4, 'BACK': 4, 'AFTER': 5, 'USE': 3, 'TWO': 3, 'HOW': 3, 'OUR': 3, 'WORK': 4, 'FIRST': 5, 'WELL': 4, 'WAY': 3, 'EVEN': 4, 'NEW': 3, 'WANT': 4, 'BECAUSE': 7, 'ANY': 3, 'THESE': 5, 'GIVE': 4, 'DAY': 3, 'MOST': 4, 'US': 2}

trigrams = ['AND', 'THA', 'ENT', 'ING', 'ION', 'TIO', 'FOR', 'NDE', 'HAS', 'NCE', 'EDT', 'TIS', 'OFT', 'STH', 'MEN']

workers = 4

roatersTestCasesList = []

for i in range(workers):
    roatersTestCasesList.append(list(roatersTestCases[i::workers]))

print(roatersTestCasesList)




# def score(text: str):
#     tally = 0

#     for key in scorer:
#         tally += text.count(key) * scorer[key]
    
#     return tally

def score(text: str):
    tally = 0

    for trigram in trigrams:
        tally += text.count(trigram)
    
    return tally


# start = time.time()

# tirgrams = ['and', 'tha', 'ent', 'ing', 'ion', 'tio', 'for', 'nde', 'has', 'nce', 'edt', 'tis', 'oft', 'sth', 'men']

trigrams = ['AND', 'THA', 'ENT', 'ING', 'ION', 'TIO', 'FOR', 'NDE', 'HAS', 'NCE', 'EDT', 'TIS', 'OFT', 'STH', 'MEN']

# print(machine.run(roaters=[machine.ROTOR_I, machine.ROTOR_II, machine.ROTOR_III], message=test, startPositions=[0, 0, 0], reflector=machine.REFLECTOR_B))

scoreCard = []
x = len(roatersTestCases)



x *= 26**3

per5 = round(x/20)

y = 0

z = 0

# message = "tgcgi vosot qgyye ugzle nuems xwpmf bbjip bmizg hmjcn nyjtv uhxmx lmyhb yvhlm clphs nvoxr djzfn sswbr otduv tbpri andkt ewohz nqwng uxvte pnehl mpmow kbask cwvcw yurwt gcput xlmwd svsrb teyji akyca obqyw qkufw oaled ixodr vagbz eckjs swtyw dpjod deqqv zkmay eqgfn xxfgq wlcxs keqms hdtmm ytefv uqvkd cniec akfil xczuv kdnbq mlylc waibb hmuby pvmxm sftre zqvgs zxqhc praqt eqoli tllfw klkqj gskxy yahix ebrxi yxvvz ebkjl hlkld bwymf hwgog gzncn exkyl udfwd rchao bkajd homcn rmnfv scbfy macug betnq wupjs txaig ladmv jquji pcegy lqzir jgmtz gwyev iafco kaxev uqkis wubfa ewtxc mrwsp esfak czpdw xsrck zdeze vwdus scizn upybc wutyb estpo mflpa whnsx drmvh wqpev ehqzt xrbxk awbjo uebxf vbnub obfwr zmgvs padwi gbxsr wqqqm dhfxu tucsa obmbw gwpen luius kkyft bxxab ouufz yfjip mfmem jrbux tshcb glmbt edqbx cutyo icefd etygf yuuxv saedz dauhs keury vqxlu emeov fnibt pknmk tenvg aomhl juqhe zwbcu xuuqt hemxj gjziz krudr lkndi xtqee nphcp rwqdo mphkq ilsrx brhwg fwigh urvrk cdrud nwnhi vfmnq cjazz yzqpl snpvv yccws vmqrl mpymi wtsgz tzpzi rgapo qyfiq wvblg jtvdy nhjbc enqky fnbiq tzxfi fnoqj nutjo ewmjy zvdwh hdtze jwwmh vzydh dkgkx irtlp cfkto uaqgj spvup xlnzl mjvks tapbg hosda shscf komcw fxzuj zxmke rfppo glirt vsysl ejqik vokjw yxkmd rmbzn nifpl phtry kvfug yhtdg qvt"
message = "tgcgit"

message = "rpnhx ldlwj kebqo ykbhm bxxzs qlrku yvtsv ameey qzamt cznqb gibch idehl pixft gydhi xxqvi cepwa zopqx lqpqi upnfz fiyho uvkmx hfhvw oiuhp exroo awdjd wsvps vxogp znces viiwx bmykc xmvox mjoym blpxf gtpxr iptkj bfutc ysnnv fntap kciey fupng hpbfq thnzx arcoi vpuwg ubyef jiojo vjkqn duvpi whybk iyuno xkoyd cfppx ggeqx akaei iigry obmuz byibm uvbaa nulrh hxdap kzyuv zvnom ahlqw c"

for roaterTestCase in roatersTestCases:
    for i in range(26):
        for j in range(26):
            for k in range(26):
                z += 1
                
                if z % per5 == 0:
                    y += 5
                    print(y)

                # x += 1
                scoreCard.append({"roaters":  list(map(lambda x: str(x), roaterTestCase)), "start positions": (i, j, k), "tally": score(machine.run(roaters=roaterTestCase, message=message, startPositions=[i, j, k], reflector=machine.REFLECTOR_B))})
                # output = 

                scoreCard = sorted(scoreCard, key=lambda x: x["tally"], reverse=True)[:15]

end = time.time()

elapsed = end - start
print(f"Elapsed time: {elapsed:.2f} seconds")


ranked = sorted(
    scoreCard,
    key=lambda x: x["tally"],
    reverse=True
)[:15]

print(ranked)

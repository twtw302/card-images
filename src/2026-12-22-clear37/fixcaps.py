s=open('caps.py').read()
def R(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
R("Paying off one car or card changes the math without a move.","Paying off one car or card raises your limit without a move.")
R("Everyone collecting at 62 to 64 claimed early","All of them claimed early")
R("The raise is 3.6% for everyone, so","The raise is 3.6% for all of these checks, so")
R("That helps everyone, whatever","That helps the whole family, whatever")
R("Forty-four of the 50","Forty-six of the 50")
R("The two airports are about half an hour apart.","The two airports sit across the bay from each other.")
R("That second group is my favorite part of the Forbes list.","That second group is the part of the Forbes list that surprised me most.")
R("She buys plain Greek yogurt because the sweetened kinds add sugar you did not choose. Fruit or a little honey at home does the same job.","The yogurt is plain because it has no added sugar. Fruit or a little honey at home lets you decide how sweet it gets.")
open('caps.py','w').write(s)

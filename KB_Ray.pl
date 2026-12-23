 
% Enter your KB below this line:

:- dynamic cuisine/1.
:- dynamic payment/1.
:- dynamic price/1.

pick_restaurant(bawarchi) :-  cuisine(Cuisine), memberOfCuisine(Cuisine , [seafood, hyderabadi, biryani, north_indian]), payment(Pay), memberOfPay(Pay , [card,etherium]),  price(Price), smallerThan(375, Price). 

pick_restaurant(pista_house) :- cuisine(Cuisine), memberOfCuisine(Cuisine , [north_indian, bakery]), payment(Pay), memberOfPay(Pay , [cash,card]), price(Price), smallerThan(400, Price). 

pick_restaurant(mainland_china) :- cuisine(Cuisine), memberOfCuisine(Cuisine , [chinese, seafood]),  payment(Pay), memberOfPay(Pay , [paytm,bitcoin]), price(Price), smallerThan(800, Price). 


memberOfCuisine([Xh|Xt], Y) :- member(Xh,Y), (length(Xt,0) -> !; memberOfCuisine(Xt, Y)). 
memberOfPay([H|T], P) :- member(H,P); memberOfPay(T,P). 

smallerThan(X,Y) :- X =< Y.

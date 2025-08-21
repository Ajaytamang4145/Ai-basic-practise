//Ancestor program using Prolog.//

% Facts
parent(alice, bob).
parent(bob, carol).
parent(carol, david).
parent(eve, alice).

% Rules
ancestor(X, Y) :- parent(X, Y).             
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).

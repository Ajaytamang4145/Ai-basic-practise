//Implementation of Family Relationship Knowledge Base Using Prolog.//

% Facts: Define parent relationships (parent(Parent, Child))
parent(john, mary).
parent(john, mike).
parent(susan, mary).
parent(susan, mike).
parent(mary, lisa).
parent(mary, tom).
parent(mike, anna).

% Facts: Define gender for individuals
male(john).
male(mike).
male(tom).

female(susan).
female(mary).
female(lisa).
female(anna).

% Rules

% Father: A father is a male parent
father(X, Y) :- parent(X, Y), male(X).

% Mother: A mother is a female parent
mother(X, Y) :- parent(X, Y), female(X).

% Grandparent: X is grandparent of Z if X is parent of Y and Y is parent of Z
grandparent(X, Z) :- parent(X, Y), parent(Y, Z).

% Sibling: X and Y share at least one parent, and X is not Y
sibling(X, Y) :- parent(P, X), parent(P, Y), X \= Y.

% Brother: A male sibling
brother(X, Y) :- sibling(X, Y), male(X).

% Sister: A female sibling
sister(X, Y) :- sibling(X, Y), female(X).

% Uncle: X is uncle of Y if X is brother of Y's parent
uncle(X, Y) :- brother(X, Z), parent(Z, Y).

% Aunt: X is aunt of Y if X is sister of Y's parent
aunt(X, Y) :- sister(X, Z), parent(Z, Y).

% Cousin: X and Y are cousins if their parents are siblings
cousin(X, Y) :- parent(PX, X), parent(PY, Y), sibling(PX, PY).
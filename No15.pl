isa(mat1, mat).
isa(cat1, cat).
isa(tom, cat).
isa(bird1, bird).
isa(cat, mammal).
isa(bird, animal).
isa(mammal, animal).

% ----- Object Properties & Actions -----
sat_on(cat1, mat1).
sat_on(cat, mat).      
caught(tom, bird1).
owned_by(tom, john).
color(tom, ginger).
likes(cat, cream).
has(mammal, fur).

% ----- Inheritance Rule -----

has_property(X, P) :- has(X, P).                        
has_property(X, P) :- isa(X, Y), has_property(Y, P).    

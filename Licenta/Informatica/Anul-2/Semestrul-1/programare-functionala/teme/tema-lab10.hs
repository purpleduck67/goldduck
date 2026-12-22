--1
data Tree = Empty | Node Int Tree Tree Tree

class ArbInfo t where
  level :: t -> Int
  sumval :: t -> Int
  nrFrunze :: t -> Int

instance ArbInfo Tree where
  level Empty = 0
  level (Node _ stanga mijloc dreapta) = 1 + max (level stanga) (max (level mijloc) (level dreapta))

  sumval Empty = 0
  sumval (Node valoare stanga mijloc dreapta) = valoare + sumval stanga + sumval mijloc + sumval dreapta

  nrFrunze Empty = 0
  nrFrunze (Node _ Empty Empty Empty) = 1
  nrFrunze (Node _ stanga mijloc dreapta) = nrFrunze stanga + nrFrunze mijloc + nrFrunze dreapta


--2
class Scalar a where
  zero :: a
  one :: a
  adds :: a -> a -> a
  mult :: a -> a -> a
  negates :: a -> a
  recips :: a -> a

instance Scalar Float where
  zero = 0
  one = 1
  adds = (+)
  mult = (*)
  negates = negate
  recips = recip

instance Scalar Double where
  zero = 0
  one = 1
  adds = (+)
  mult = (*)
  negates = negate
  recips = recip

instance Scalar Rational where
  zero = 0
  one = 1
  adds = (+)
  mult = (*)
  negates = negate
  recips = recip


--3
class Scalar a => Vector v a where
  zerov :: v a
  onev :: v a
  addv :: v a -> v a -> v a
  smult :: a -> v a -> v a
  negatev :: v a -> v a

data Vector2 a = Vector2 a a

data Vector3 a = Vector3 a a a

instance Scalar a => Vector Vector2 a where
  zerov = Vector2 zero zero
  onev = Vector2 one one
  addv (Vector2 x y) (Vector2 u v) = Vector2 (adds x u) (adds y v)
  smult scalar (Vector2 x y) = Vector2 (mult scalar x) (mult scalar y)
  negatev (Vector2 x y) = Vector2 (negates x) (negates y)

instance Scalar a => Vector Vector3 a where
  zerov = Vector3 zero zero zero
  onev = Vector3 one one one
  addv (Vector3 x y z) (Vector3 u v w) = Vector3 (adds x u) (adds y v) (adds z w)
  smult scalar (Vector3 x y z) = Vector3 (mult scalar x) (mult scalar y) (mult scalar z)
  negatev (Vector3 x y z) = Vector3 (negates x) (negates y) (negates z)

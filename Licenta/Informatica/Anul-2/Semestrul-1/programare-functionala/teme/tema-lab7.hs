import Data.List (nub)
import Data.Maybe (fromJust)

type Nume = String

data Prop
  = Var Nume
  | F
  | T
  | Not Prop
  | Prop :|: Prop
  | Prop :&: Prop
  | Prop :->: Prop
  | Prop :<->: Prop
  deriving Eq

--8
infixr 0 :<->:
infixr 1 :->:
infixr 2 :|:
infixr 3 :&:

--1
p1, p2, p3 :: Prop
p1 = (Var "P" :|: Var "Q") :&: (Var "P" :&: Var "Q")
p2 = (Var "P" :|: Var "Q") :&: (Not (Var "P") :&: Not (Var "Q"))
p3 = (Var "P" :&: (Var "Q" :|: Var "R")) :&: ((Not (Var "P") :|: Not (Var "Q")) :&: (Not (Var "P") :|: Not (Var "R")))




--2
instance Show Prop where
  show (Var nume) = nume
  show F = "F"
  show T = "T"
  show (Not p) = "(~" ++ show p ++ ")"
  show (p :|: q) = "(" ++ show p ++ "|" ++ show q ++ ")"
  show (p :&: q) = "(" ++ show p ++ "&" ++ show q ++ ")"

  show (p :->: q) = "(" ++ show p ++ "->" ++ show q ++ ")"
  show (p :<->: q) = "(" ++ show p ++ "<->" ++ show q += ")"

-- test_ShowProp :: Bool 
-- test_ShowProp = show (Not (Var "P") :&: Var "Q") == "((~P)&Q)"





type Env = [(Nume, Bool)]
impureLookup :: Eq a => a -> [(a, b)] -> b
impureLookup a = fromJust . lookup a


--3
eval :: Prop -> Env -> Bool
eval (Var nume) env = impureLookup nume env
eval F _ = False
eval T _ = True
eval (Not p) env = not (eval p env)
eval (p :|: q) env = eval p env || eval q env
eval (p :&: q) env = eval p env && eval q env

eval (p :->: q) env = not (eval p env) || eval q env
eval (p :<->: q) env = eval p env == eval q env




--4
variabile :: Prop -> [Nume]
variabile p = nub (colect p)
  where
    colect (Var nume) = [nume]
    colect F = []
    colect T = []
    colect (Not q) = colect q
    colect (q :|: r) = colect q ++ colect r
    colect (q :&: r) = colect q ++ colect r

    colect (q :->: r) = colect q ++ colect r
    colect (q :<->: r) = colect q ++ colect r


--5
envs :: [Nume] -> [Env]
envs [] = [[]]
envs (nume : numeRamase) = [(nume, valoare) : env | valoare <- [False, True], env <- medii] where medii = envs numeRamase


--6
satisfiabila :: Prop -> Bool
satisfiabila p = any (eval p) (envs (variabile p))


--7
valida :: Prop -> Bool
valida p = not (satisfiabila (Not p))


--9
echivalenta :: Prop -> Prop -> Bool
echivalenta p q = valida (p :<->: q)
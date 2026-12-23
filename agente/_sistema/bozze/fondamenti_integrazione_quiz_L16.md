@@ dopo cap9.46
## Esercizi: la conclusione segue dalle premesse?
Dal quiz riassuntivo della lezione 16 (soluzioni nostre, controllate con le tavole di verità). Per dire **no** basta un controesempio: valori con tutte le premesse vere e la conclusione falsa. Per trovarlo si parte dalla conclusione e la si rende falsa.

- A → B, B → C ∴ C → A. **No**: A falsa, C vera (B qualsiasi). È l'errore di rovesciare un'implicazione.
- A → B, C → D ∴ (A ∧ C) → (C ∧ D). **Sì**: da C si ha D, e C c'è già. La premessa A → B non serve.
- N → (D → P), N → D ∴ N → P. **Sì**: con N vera si ricavano D e D → P, quindi P.
- B ∴ (B ∨ C) ∧ (B ∨ D). **Sì**: due addizioni e una congiunzione.
- D ∨ F, K → ¬F ∴ ¬F → (D ∨ K). **Sì**: con F falsa, da D ∨ F segue D.
- (G ∨ A) → (H → B), (H → (H ∧ B)) → K ∴ G → K. **Sì**: G dà G ∨ A, quindi H → B, che equivale a H → (H ∧ B), e quindi K.
- I → (J → K) ∴ (I → J) → K. **No**: I falsa e K falsa (J qualsiasi).
- H → (D → (B ∨ P)), D ∨ P ∴ H → P. **No**: H, D, B vere e P falsa.
- (G → B) ∧ (¬G → N), B ∨ ¬N ∴ N ∨ ¬B. **No**: G e B vere, N falsa.

Trappola d'esame: I → (J → K) equivale a (I ∧ J) → K, non a (I → J) → K. Le parentesi dell'implicazione non si spostano.

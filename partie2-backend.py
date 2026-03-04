class Task:
    # Liste de toutes les tâches créées
    Liste_des_taches = []

    # constructeur
    def __init__(self, name, project, priority,
                 is_blocked=False, block_reason=None):
        self.name = name
        self.project = project
        self.priority = priority  # 1 = haute, 3 = basse
        self.is_blocked = is_blocked
        self.block_reason = block_reason

        # Ajouter la tâche à la liste globale
        Task.Liste_des_taches.append(self)

    # methode pour marquer bloquée
    def ajout_tache_bloquer(self, is_blocked, block_reason=None):
        if is_blocked:
            if block_reason is None or block_reason.strip() == "":
                raise ValueError("Une tâche bloquée doit avoir une raison valide.")
            self.is_blocked = True
            self.block_reason = block_reason.strip()
        else:
            self.is_blocked = False
            self.block_reason = None

    # format d'affichage d'une tâche
    def __repr__(self):
        return f"\n* Tache: '{self.name}'\n -> Projet: {self.project}\n -> Priorité: {self.priority}\n -> {'Bloquée' if self.is_blocked else 'Non bloquée'}\n"

    # méthode de classe pour filtrer, trier et afficher les tâches bloquées
    @classmethod
    def affichage_taches_bloquer(cls):
        blocked_tasks = [task for task in cls.Liste_des_taches if task.is_blocked]
        if not blocked_tasks:
            print("\n Aucune tâche bloquée !")
            return

        # tri par priorité puis nom
        blocked_tasks.sort(key=lambda task: (task.priority, task.name.lower()))

        # affichage
        print("\n ======= Liste des tâches bloquées triées =======")
        for task in blocked_tasks:
            print(task)


if __name__ == "__main__":
    # Création des tâches exemples pour tester le filtre
    Task("Configurer le serveur", "Implémentation Client A", 2)
    Task("Rédiger la documentation", "Projet interne", 3)
    Task("Mettre à jour le schéma de données", "Implémentation Client B", 1)

    # Marquer certaines tâches comme bloquées
    Task.Liste_des_taches[0].ajout_tache_bloquer(True, "En attente du client")
    Task.Liste_des_taches[2].ajout_tache_bloquer(True, "Problème de maquette")

    # Afficher les tâches bloquées directement via la classe
    Task.affichage_taches_bloquer()
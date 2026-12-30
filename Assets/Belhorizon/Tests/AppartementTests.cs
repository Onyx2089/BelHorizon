using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UIElements;

namespace Belhorizon
{
    /// <summary>Mesures et passages de l'appartement, dans le repère du plan complet.</summary>
    public class AppartementTests
    {
        Transform racine;
        Vector3 depart;
        float directionDepart;
        DeplacementElias elias;
        CharacterController corps;
        Keyboard clavier;
        Mouse souris;
        InputSettings.EditorInputBehaviorInPlayMode ancienComportement;
        InputSettings.BackgroundBehavior ancienArrierePlan;

        [UnitySetUp]
        public IEnumerator Preparer()
        {
            ancienComportement = InputSystem.settings.editorInputBehaviorInPlayMode;
            ancienArrierePlan = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.editorInputBehaviorInPlayMode = InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            clavier = InputSystem.AddDevice<Keyboard>();
            souris = InputSystem.AddDevice<Mouse>();
            Time.captureFramerate = 60;
            // Un essai de l'agence a pu demander le retour.
            RetourAppartement.Demande = false;
            yield return SceneManager.LoadSceneAsync("Appartement");
            racine = GameObject.Find("Appartement").transform;
            elias = Object.FindAnyObjectByType<DeplacementElias>();
            corps = elias.GetComponent<CharacterController>();
            for (int i = 0; i < 10; i++) yield return null;
            // Le jeu commence dans le hall. Les autres tests partent du palier, devant la porte.
            (depart, directionDepart) = (elias.transform.position, elias.transform.eulerAngles.y);
            elias.Placer(Monde(5.5f, 0.05f, 2.2f), 0, false);
            yield return null;
        }

        [TearDown]
        public void Ranger()
        {
            Time.captureFramerate = 0;
            InputSystem.RemoveDevice(clavier);
            InputSystem.RemoveDevice(souris);
            InputSystem.settings.editorInputBehaviorInPlayMode = ancienComportement;
            InputSystem.settings.backgroundBehavior = ancienArrierePlan;
        }

        Vector3 Monde(float x, float y, float z) => racine.TransformPoint(new Vector3(x, y, z));
        static Appareil Appareil(string id) => Object.FindAnyObjectByType<Piratage>().Appareils.Single(a => a.Id == id);
        Vector3 Place => racine.InverseTransformPoint(elias.transform.position);

        float Rayon(float x, float y, float z, Vector3 sens)
        {
            Assert.IsTrue(Physics.Raycast(Monde(x, y, z), sens, out var touche, 30), $"rien depuis {x} ; {z} vers {sens}");
            return touche.distance;
        }

        // Distance entre les murs, mesurée au-dessus des meubles. Les murs font 20 cm, centrés sur les lignes du plan.
        [UnityTest]
        public IEnumerator Les_Pieces_Ont_Les_Mesures_Du_Plan()
        {
            Assert.AreEqual(new Vector3(2.3f, 3, 4.9f), racine.position);
            void Piece(string nom, float x, float z, float largeur, float longueur)
            {
                const float y = 2.45f;
                Assert.AreEqual(largeur - 0.2f, Rayon(x, y, z, Vector3.left) + Rayon(x, y, z, Vector3.right), 0.01f, nom + ", largeur");
                Assert.AreEqual(longueur - 0.2f, Rayon(x, y, z, Vector3.back) + Rayon(x, y, z, Vector3.forward), 0.01f, nom + ", longueur");
                Assert.AreEqual(2.6f, Rayon(x, y, z, Vector3.up) + y, 0.01f, nom + ", plafond");
            }
            Piece("salon", 5.8f, 7, 5, 6.6f);
            Piece("entrée", 6.5f, 4.2f, 5, 2.4f);
            Piece("cuisine", 3.3f, 8.2f, 4, 4.4f);
            Piece("chambre d'Elias", 2, 6, 4, 4.6f);
            Piece("chambre d'Hélène", 10, 8.5f, 4, 5);
            Piece("salle de bain", 10, 5.5f, 4, 4);
            // À côté de l'ascenseur, qui monte jusqu'au plafond.
            Piece("palier", 5, 2.5f, 7, 2.9f);
            Piece("atelier", 8.5f, 1, 4, 2.9f);

            void Passage(string nom, float x, float z, bool versX, float largeur)
            {
                Vector3 a = versX ? Vector3.left : Vector3.back;
                Assert.AreEqual(largeur, Rayon(x, 1, z, a) + Rayon(x, 1, z, -a), 0.01f, nom);
                Assert.AreEqual(2.2f, Rayon(x, 1, z, Vector3.up) + 1, 0.01f, nom + ", hauteur");
            }
            Passage("porte d'entrée", 5.5f, 3, true, 1);
            Passage("entrée vers salon", 6.5f, 5.4f, true, 2.2f);
            Passage("salon vers cuisine", 4, 9.9f, false, 1.4f);
            Passage("salle de bain", 9, 4.4f, false, 1);
            Passage("chambre d'Elias", 4, 6.5f, false, 1);
            Passage("chambre d'Hélène", 9, 9.9f, false, 1);
            Passage("passage secret", 8.1f, 3, true, 1);
            yield break;
        }

        // Tous les endroits accessibles à pied à l'étage, sur une grille de 10 cm.
        [UnityTest]
        public IEnumerator On_Peut_Aller_Dans_Toutes_Les_Pieces_Sans_Sortir()
        {
            elias.enabled = false; corps.enabled = false;
            Physics.SyncTransforms();
            bool Libre(Vector2Int c)
            {
                Vector3 p = Monde(c.x * 0.1f, 0, c.y * 0.1f);
                return Physics.Raycast(p + Vector3.up * 0.2f, Vector3.down, 0.25f) && !Physics.CheckCapsule(p + Vector3.up * 0.35f, p + Vector3.up * 1.5f, 0.3f);
            }
            var vus = new HashSet<Vector2Int>();
            void Parcourir()
            {
            vus.Clear();
            var file = new Queue<Vector2Int>();
            var depart = new Vector2Int(55, 22);
            Assert.IsTrue(Libre(depart));
            vus.Add(depart); file.Enqueue(depart);
            while (file.Count > 0)
            {
                var c = file.Dequeue();
                Assert.IsTrue(c.x > 0 && c.x < 130 && c.y > 1 && c.y < 120, $"sortie de l'appartement en {c}");
                foreach (var d in new[] { Vector2Int.up, Vector2Int.down, Vector2Int.left, Vector2Int.right })
                    if (!vus.Contains(c + d) && Libre(c + d)) { vus.Add(c + d); file.Enqueue(c + d); }
            }
            }
            // Sans la clé, on reste sur le palier.
            Parcourir();
            Assert.IsFalse(vus.Contains(new Vector2Int(55, 42)), "appartement ouvert sans la clé");
            racine.Find("Meubles/Porte d'entrée").gameObject.SetActive(false);
            Physics.SyncTransforms();
            // Ensuite : la chambre d'Elias est verrouillée et l'atelier caché.
            Parcourir();
            Assert.IsFalse(vus.Contains(new Vector2Int(26, 53)), "chambre d'Elias ouverte");
            // Sa porte reste ouverte exprès jusqu'à la finalisation : le contrôle revient dès qu'elle est fermée.
            if (racine.Find("Meubles/Porte d'Hélène").gameObject.activeInHierarchy) Assert.IsFalse(vus.Contains(new Vector2Int(110, 94)), "chambre d'Hélène ouverte");
            Assert.IsFalse(vus.Contains(new Vector2Int(100, 11)), "atelier ouvert");
            Assert.IsTrue(vus.Contains(new Vector2Int(81, 41)), "dressing inaccessible");
            Assert.IsFalse(vus.Contains(new Vector2Int(81, 35)), "on traverse les vêtements");
            racine.Find("Meubles/Porte d'Elias").gameObject.SetActive(false);
            racine.Find("Meubles/Porte d'Hélène").gameObject.SetActive(false);
            var fond = Object.FindAnyObjectByType<FondSecret>();
            fond.Utiliser();
            yield return Jusqua(() => fond.Ouvert, 3, "fond ouvert");
            Physics.SyncTransforms();
            Parcourir();
            void Atteint(string nom, float x, float z) =>
                Assert.IsTrue(vus.Contains(new Vector2Int(Mathf.RoundToInt(x * 10), Mathf.RoundToInt(z * 10))), nom + " inaccessible");
            Atteint("palier", 5, 1.5f);
            Atteint("entrée", 6.5f, 4.2f);
            Atteint("interphone", 4.9f, 4);
            Atteint("salon, derrière la chaise", 6.2f, 9.8f);
            Atteint("salon, à droite de la chaise", 7f, 10.4f);
            Atteint("prise réseau", 8.5f, 10.8f);
            Atteint("lampe", 5, 6.3f);
            Atteint("mur d'enquête", 8, 7);
            Atteint("radio", 6.3f, 7.2f);
            Atteint("cuisine, photo", 2.2f, 8.2f);
            Atteint("cuisine, plan de travail", 2, 10.7f);
            Atteint("chambre d'Elias", 2.6f, 5.3f);
            Atteint("chambre d'Hélène", 11, 9.4f);
            Atteint("salle de bain", 11, 5);
            Atteint("toilettes", 10.1f, 4.2f);
            Atteint("lavabo", 11.8f, 5.6f);
            Atteint("fenêtre de la cuisine", 1.1f, 10);
            Atteint("penderie", 8.1f, 3.5f);
            Atteint("atelier, ordinateur", 10, 1.1f);
            Debug.Log("DIAG surface au sol : " + (vus.Count * 0.01f).ToString("0.0") + " m²");
            yield break;
        }

        void Avancer(Vector2 but)
        {
            for (int i = 0; i < 400; i++)
            {
                Vector3 vers = new Vector3(but.x, 0, but.y) - Place;
                vers.y = 0;
                if (vers.magnitude < 0.05f) return;
                corps.Move(Vector3.ClampMagnitude(vers, 0.05f) + Vector3.down * 0.1f);
            }
            Assert.Fail($"bloqué en {Place}, vers {but}");
        }

        [UnityTest]
        public IEnumerator L_Escalier_Se_Descend_Et_Se_Remonte()
        {
            elias.enabled = false;
            elias.Placer(Monde(4, 0.05f, 2.25f), 270, false);
            Avancer(new Vector2(0.7f, 2.25f));
            Assert.AreEqual(-1.5f, Place.y, 0.06f, "demi-palier");
            Avancer(new Vector2(0.7f, 0.85f));
            Avancer(new Vector2(3.9f, 0.85f));
            Assert.AreEqual(-3f, Place.y, 0.06f, "bas de l'escalier");
            Avancer(new Vector2(0.7f, 0.85f));
            Avancer(new Vector2(0.7f, 2.25f));
            Avancer(new Vector2(4, 2.25f));
            Assert.AreEqual(0f, Place.y, 0.06f, "retour au palier");
            // La grille ferme l'escalier qui monte.
            Avancer(new Vector2(4, 0.9f));
            for (int i = 0; i < 80; i++) corps.Move(new Vector3(-0.05f, -0.02f, 0));
            Assert.Greater(Place.x, 3.4f, "passe à travers la grille");
            Assert.AreEqual(0f, Place.y, 0.06f, "monte plus haut");
            Avancer(new Vector2(4, 2.25f));

            // Avec la vraie touche : une volée dans chaque sens, à la vitesse normale.
            elias.enabled = true;
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            elias.Placer(Monde(4, 0.05f, 2.25f), 270, false);
            for (int i = 0; i < 75; i++) yield return null;
            Assert.AreEqual(-1.5f, Place.y, 0.06f, "descendu en marchant");
            Assert.Less(Place.x, 0.9f);
            elias.Placer(elias.transform.position, 90, false);
            for (int i = 0; i < 75; i++) yield return null;
            Assert.AreEqual(0f, Place.y, 0.06f, "remonté en marchant");
            Assert.Greater(Place.x, 3.8f);
        }

        // ---------- Rez-de-chaussée, dans le repère de son plan ----------

        [UnityTest]
        public IEnumerator Le_Rez_De_Chaussee_A_Les_Mesures_Du_Plan()
        {
            float Mesure(float x, float y, float z, Vector3 sens)
            {
                Assert.IsTrue(Physics.Raycast(new Vector3(x, y, z), sens, out var touche, 30), $"rien depuis {x} ; {z} vers {sens}");
                return touche.distance;
            }
            void Piece(string nom, float x, float z, float largeur, float longueur)
            {
                Assert.AreEqual(largeur - 0.2f, Mesure(x, 2.5f, z, Vector3.left) + Mesure(x, 2.5f, z, Vector3.right), 0.01f, nom + ", largeur");
                Assert.AreEqual(longueur - 0.2f, Mesure(x, 2.5f, z, Vector3.back) + Mesure(x, 2.5f, z, Vector3.forward), 0.01f, nom + ", longueur");
                Assert.AreEqual(2.7f, Mesure(x, 2.5f, z, Vector3.up) + 2.5f, 0.01f, nom + ", plafond");
            }
            Piece("couloir", 3, 3.6f, 13.5f, 2.4f);
            Piece("vélos", 11, 6, 4, 3.1f);
            Piece("poubelles", 6, 1.5f, 5, 2.4f);
            Piece("local technique", 15, 2.5f, 4.5f, 5);
            void Passage(string nom, float x, float z, bool versX)
            {
                Vector3 a = versX ? Vector3.left : Vector3.back;
                Assert.AreEqual(1.2f, Mesure(x, 1.8f, z, a) + Mesure(x, 1.8f, z, -a), 0.01f, nom);
                Assert.AreEqual(2.2f, Mesure(x, 1.8f, z, Vector3.up) + 1.8f, 0.01f, nom + ", hauteur");
            }
            Passage("vélos", 11.5f, 4.8f, true);
            Passage("poubelles", 7.6f, 2.4f, true);
            Passage("local technique", 13.5f, 3.6f, false);
            // Depuis l'armoire réseau, on voit la porte de sortie au bout du couloir.
            Assert.IsTrue(Physics.Raycast(new Vector3(16.6f, 1.65f, 3.6f), Vector3.left, out var vu, 30));
            Assert.AreEqual("Porte de sortie", vu.collider.name);
            yield break;
        }

        [UnityTest]
        public IEnumerator On_Descend_Partout_Au_Rez_De_Chaussee_Sans_Sortir()
        {
            void Aller(string nom, float x, float z, float hauteur = 0)
            {
                Avancer(new Vector2(x - racine.position.x, z - racine.position.z));
                Assert.AreEqual(hauteur, elias.transform.position.y, 0.06f, nom);
            }
            elias.enabled = false;
            elias.Placer(Monde(4, 0.05f, 2.25f), 270, false);
            Aller("demi-palier", 3, 7.15f, 1.5f);
            Aller("demi-palier", 3, 5.75f, 1.5f);
            Aller("bas de l'escalier", 7, 5.75f);
            Aller("couloir", 7, 3.7f);
            Aller("sortie", 0.6f, 3.7f);
            Aller("poubelles, passage", 7.6f, 3.6f);
            Aller("poubelles", 7.6f, 1.6f);
            Aller("couloir", 7.6f, 3.6f);
            Aller("vélos, passage", 11.5f, 3.6f);
            Aller("vélos", 11.5f, 6.5f);
            Aller("couloir", 11.5f, 3.6f);
            Aller("armoire réseau", 16.7f, 3.6f);

            // On marche partout où il y a la place : on ne sort jamais du bâtiment.
            corps.enabled = false;
            Physics.SyncTransforms();
            bool Libre(Vector2Int c)
            {
                var p = new Vector3(c.x * 0.1f, 0, c.y * 0.1f);
                return Physics.Raycast(p + Vector3.up * 0.15f, Vector3.down, 0.2f) && !Physics.CheckCapsule(p + Vector3.up * 0.35f, p + Vector3.up * 1.5f, 0.3f);
            }
            var depart = new Vector2Int(70, 36);
            Assert.IsTrue(Libre(depart));
            var vus = new HashSet<Vector2Int> { depart };
            var file = new Queue<Vector2Int>(vus);
            while (file.Count > 0)
            {
                var c = file.Dequeue();
                Assert.IsTrue(c.x > 0 && c.x < 180 && c.y > 0 && c.y < 79, $"sortie du rez-de-chaussée en {c}");
                foreach (var d in new[] { Vector2Int.up, Vector2Int.down, Vector2Int.left, Vector2Int.right })
                    if (!vus.Contains(c + d) && Libre(c + d)) { vus.Add(c + d); file.Enqueue(c + d); }
            }
            Debug.Log("DIAG surface du rez-de-chaussée : " + (vus.Count * 0.01f).ToString("0.0") + " m²");
            yield break;
        }

        [UnityTest]
        public IEnumerator Les_Objets_Du_Rez_Gardent_Les_Proportions()
        {
            var rez = GameObject.Find("Rez-de-chaussée").transform;
            foreach (var (modele, cube) in new[] { ("PorteSortie", "Porte de sortie"), ("BorneSortie", "Interphone de la sortie"), ("BoitesLettres", "Boîtes aux lettres"), ("AscenseurBas", "Ascenseur du bas"),
                ("VeloPetit", "Petit vélo"), ("CartonLettres", "Carton de lettres"), ("VeloGauche", "Vélo, gauche"), ("VeloDroite", "Vélo, droite"), ("BacGauche", "Poubelle, gauche"), ("Robinet", "Seau du robinet"), ("BacMilieu", "Poubelle, milieu"), ("BacDroite", "Poubelle, droite"),
                ("Compteurs", "Compteurs"), ("EtabliLocal", "Meuble du local"), ("ArmoireRez", "Armoire réseau du local") })
            {
                var objet = rez.Find("Meubles/" + cube);
                Assert.IsNull(objet.GetComponent<Renderer>(), cube + " doit être invisible");
                var place = objet.GetComponent<Collider>().bounds;
                var vu = rez.Find("Rez-de-chaussée, objets/" + modele).GetComponentInChildren<Renderer>().bounds;
                Assert.AreEqual(0, vu.min.y, 0.02f, modele + " ne touche pas le sol");
                place.Expand(0.04f);
                Assert.IsTrue(place.Contains(vu.min) && place.Contains(vu.max), $"{modele} dépasse : {vu} hors de {place}");
            }
            foreach (Transform cube in rez.Find("Meubles")) Assert.IsNull(cube.GetComponent<Renderer>(), cube.name + " est encore gris");
            foreach (var rendu in rez.GetComponentsInChildren<MeshRenderer>())
                foreach (var mat in rendu.sharedMaterials) StringAssert.Contains("Universal Render Pipeline", mat.shader.name, rendu.name);
            yield break;
        }

        [UnityTest]
        public IEnumerator Images_Du_Rez_De_Chaussee()
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) Assert.Ignore("seulement pendant les contrôles");
            var vue = Camera.main;
            elias.enabled = false;
            void Prendre(string nom, int largeur, int hauteur)
            {
                var image = new RenderTexture(largeur, hauteur, 24);
                vue.targetTexture = image;
                vue.Render();
                RenderTexture.active = image;
                var texture = new Texture2D(largeur, hauteur);
                texture.ReadPixels(new Rect(0, 0, largeur, hauteur), 0, 0);
                File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
                RenderTexture.active = null;
                vue.targetTexture = null;
            }
            vue.transform.SetParent(null);
            foreach (var rendu in elias.GetComponentsInChildren<Renderer>()) rendu.enabled = false;
            foreach (var (nom, x, y, z, angle, bas) in new[] { ("rez-1-escalier", 3f, 3.1f, 5.7f, 88f, 24f), ("rez-2-arrivee", 6.6f, 1.65f, 7.2f, 150f, 14f), ("rez-3-sortie", 7f, 1.65f, 3.6f, 270f, 8f), ("rez-4-local", 9.5f, 1.65f, 3.6f, 90f, 8f), ("rez-5-depuis-local", 16.6f, 1.65f, 3.6f, 270f, 6f),
                ("rez-6-velos", 11.5f, 1.65f, 4.6f, 0f, 14f), ("rez-7-poubelles", 7.6f, 1.65f, 2.6f, 190f, 18f), ("rez-8-remonter", 8f, 1.65f, 6f, 262f, 0f),
                ("rez-9-porte", 1.9f, 1.65f, 3.5f, 276f, 8f), ("rez-10-armoire", 15.4f, 1.65f, 3.3f, 82f, 14f), ("rez-11-boites", 3.4f, 1.65f, 4.3f, 205f, 22f), ("rez-12-etabli", 15.6f, 1.65f, 3.6f, 190f, 20f),
                ("rez-13-affiche", 2f, 1.65f, 3.3f, 0f, 0f), ("rez-14-liege", 5.3f, 1.65f, 3.6f, 180f, 0f), ("rez-15-ascenseur", 6.8f, 1.65f, 5.9f, 90f, 4f), ("rez-16-morel", 3.05f, 1.6f, 3.6f, 184f, 34f),
                ("rez-17-liege-gauche", 5.65f, 1.65f, 3.15f, 180f, 0f), ("rez-18-liege-droite", 4.95f, 1.65f, 3.15f, 180f, 0f), ("rez-19-papiers", 7.8f, 1.6f, 5.85f, 90f, 4f), ("rez-21-cle", 3.12f, 1.5f, 3.45f, 184f, 48f), ("rez-20-lettres", 2.9f, 1.1f, 3.9f, 190f, 50f),
                ("rez-22-bacs", 7f, 1.65f, 2.2f, 180f, 24f), ("rez-23-retours", 9f, 1.5f, 1.9f, 162f, 42f), ("rez-24-robinet", 8.9f, 1.4f, 1.55f, 100f, 34f), ("rez-25-extincteur", 9.5f, 1.4f, 3.5f, 176f, 10f), ("rez-26-interphone", 0.6f, 1.45f, 3.7f, 344f, 34f),
                ("rez-27-velos", 11.6f, 1.65f, 5f, 0f, 24f), ("rez-28-petitvelo", 12.1f, 1.4f, 5.9f, 90f, 36f), ("rez-29-casques", 11.1f, 1.6f, 6.05f, 270f, 6f),
                ("rez-30-tuyaux", 1f, 1.65f, 3.4f, 78f, -14f), ("rez-31-milieu", 7.5f, 1.65f, 3f, 10f, -24f), ("rez-32-cables", 14.1f, 1.65f, 3f, 78f, -16f), ("rez-33-compteurs", 15.5f, 1.65f, 3.5f, 0f, 14f), ("rez-34-serveur", 15.7f, 1.6f, 3.6f, 90f, 12f), ("rez-35-table", 15.2f, 1.6f, 2.9f, 180f, 30f), ("rez-36-lampe", 7.6f, 1.6f, 2.8f, 0f, -48f), ("rez-37-murvelos", 10f, 1.65f, 5.2f, 48f, 4f), ("rez-38-murlocal", 17f, 1.65f, 5f, 232f, 6f), ("rez-39-murbacs", 9.5f, 1.65f, 2f, 245f, 8f), ("rez-40-pied", 8.3f, 1.65f, 3f, 325f, 4f),
                ("pal-1", 8.5f, 4.65f, 7.2f, 251f, 8f), ("pal-2", 3.05f, 3.15f, 7.45f, 123f, -22f), ("pal-3", 6.1f, 4.65f, 7.3f, 114f, 10f), ("pal-4", 7.05f, 4.5f, 5.85f, 266f, 6f), ("pal-5", 6.6f, 4.5f, 5.9f, 270f, -35f), ("pal-6", 3f, 3.1f, 5.7f, 88f, 24f), ("pal-7", 6.9f, 4.65f, 6.3f, 95f, 4f), ("rez-41-bouton", 7.5f, 1.5f, 5.4f, 96f, 12f) })
            {
                vue.transform.SetPositionAndRotation(new Vector3(x, y, z), Quaternion.Euler(bas, angle, 0));
                yield return null;
                Prendre(nom, 1200, 675);
            }
            racine.gameObject.SetActive(false);
            GameObject.Find("Rez-de-chaussée").transform.Find("Plafonds").gameObject.SetActive(false);
            vue.orthographic = true;
            vue.orthographicSize = 4.6f;
            vue.nearClipPlane = 12.4f; // coupe juste sous le plafond
            vue.transform.SetPositionAndRotation(new Vector3(9, 15, 4), Quaternion.Euler(90, 0, 0));
            yield return null;
            Prendre("rez-plan", 1500, 720);
        }

        [UnityTest]
        public IEnumerator Images_Des_Prises()
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) Assert.Ignore("seulement pendant les contrôles");
            var vue = Camera.main;
            elias.enabled = false;
            foreach (var rendu in elias.GetComponentsInChildren<Renderer>()) rendu.enabled = false;
            vue.transform.SetParent(null);
            var lampe = vue.gameObject.AddComponent<Light>();
            lampe.range = 5;
            lampe.intensity = 1.2f;
            Groupe("Lampes de l'atelier").Allumer(true, true);
            foreach (var (nom, oeil, cible) in new[] { ("prise-lampe", new Vector3(5.6f, 1.5f, 7.7f), new Vector3(4.65f, 0.35f, 5.6f)), ("prise-moka", new Vector3(7.6f, 1.6f, 9.2f), new Vector3(7.3f, 0.55f, 11.6f)), ("prise-moka-pres", new Vector3(7.75f, 0.75f, 10.75f), new Vector3(8.1f, 0.15f, 11.85f)),
                ("prise-elias", new Vector3(1.75f, 1.45f, 5), new Vector3(2.45f, 0.5f, 3.2f)), ("prise-helene", new Vector3(11.2f, 1.35f, 8), new Vector3(12.75f, 0.4f, 8.95f)), ("prise-atelier", new Vector3(8.3f, 1.5f, 2), new Vector3(9.6f, 0.4f, 2.5f)),
                ("ville-salon", new Vector3(7f, 1.65f, 9.3f), new Vector3(6.55f, 1.62f, 12f)), ("ville-salon-gauche", new Vector3(7.45f, 1.65f, 11f), new Vector3(5.2f, 1.7f, 12f)), ("ville-salon-droite", new Vector3(5.6f, 1.65f, 11f), new Vector3(7.8f, 1.7f, 12f)), ("ville-helene", new Vector3(11.1f, 1.65f, 10.4f), new Vector3(11.1f, 1.7f, 12f)), ("ville-elias", new Vector3(1.2f, 1.65f, 5.3f), new Vector3(0f, 1.65f, 5.3f)), ("ville-elias-gauche", new Vector3(0.6f, 1.65f, 5.8f), new Vector3(0f, 1.65f, 5f)), ("ville-cuisine", new Vector3(1.3f, 1.65f, 9.9f), new Vector3(0f, 1.65f, 9.9f)), ("ville-cuisine-droite", new Vector3(0.7f, 1.65f, 9.4f), new Vector3(0f, 1.65f, 10.2f)), ("ville-sortie", new Vector3(-3.3f, -1.35f, -1.3f), new Vector3(-20f, -0.8f, -1.3f)), ("ville-sortie-hall", new Vector3(1.2f, -1.35f, -1.3f), new Vector3(-20f, -1.2f, -1.3f)), ("atelier-entree", new Vector3(7.75f, 1.65f, 2.6f), new Vector3(10.4f, 1.1f, 1.2f)), ("atelier-bureau", new Vector3(9.4f, 1.6f, 0.8f), new Vector3(10.6f, 0.85f, 2)), ("atelier-outils", new Vector3(8.9f, 1.6f, 2.6f), new Vector3(9.5f, 1.45f, 0.3f)), ("plantes-cuisine", new Vector3(3.95f, 1.65f, 9.95f), new Vector3(0.1f, 1.35f, 9.9f)), ("plantes-fenetre", new Vector3(1.7f, 1.6f, 10.15f), new Vector3(0.12f, 1.5f, 9.88f)), ("plantes-sol", new Vector3(3, 1.5f, 10.6f), new Vector3(0.4f, 0.7f, 8.3f)),
                ("plante-helene", new Vector3(11.3f, 1.6f, 8.6f), new Vector3(9.95f, 1.4f, 11.5f)), ("plante-lavabo", new Vector3(11.4f, 1.5f, 5.1f), new Vector3(12.55f, 0.85f, 5.65f)), ("toilettes", new Vector3(10.6f, 1.6f, 6.2f), new Vector3(10.1f, 1, 3.3f)) })
            {
                lampe.enabled = !nom.StartsWith("atelier") && !nom.StartsWith("ville");
                vue.transform.position = Monde(oeil.x, oeil.y, oeil.z);
                vue.transform.LookAt(Monde(cible.x, cible.y, cible.z));
                yield return null;
                var image = new RenderTexture(1200, 675, 24);
                vue.targetTexture = image;
                vue.Render();
                RenderTexture.active = image;
                var texture = new Texture2D(1200, 675);
                texture.ReadPixels(new Rect(0, 0, 1200, 675), 0, 0);
                File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
                RenderTexture.active = null;
                vue.targetTexture = null;
            }
        }

        // On pousse Elias contre tout, dans 16 directions, debout puis accroupi. Il ne monte sur aucun meuble.
        // Le petit soulèvement dans un coin est corrigé par DeplacementElias, testé plus bas.
        [UnityTest]
        public IEnumerator Elias_Ne_Traverse_Rien_Et_Ne_Tombe_Pas()
        {
            elias.enabled = false;
            // Un départ est dans la penderie : les vêtements doivent être écartés, sinon leur boîte pousse Elias sous le sol.
            GameObject.Find("Vêtements du dressing, à écarter").GetComponent<BoxCollider>().enabled = false;
            foreach (float taille in new[] { 1.8f, 0.9f })
            {
                corps.height = taille; corps.center = Vector3.up * taille / 2;
                foreach (var d in new[] { new Vector2(5.5f, 2), new Vector2(4.2f, 0.8f), new Vector2(6.5f, 4.2f), new Vector2(8.1f, 3.4f), new Vector2(8.5f, 0.8f), new Vector2(10, 1), new Vector2(6.5f, 9.8f), new Vector2(8.4f, 10.7f), new Vector2(5, 6.5f), new Vector2(2.2f, 8.2f), new Vector2(2, 10.6f), new Vector2(2.6f, 5.3f), new Vector2(11, 9), new Vector2(11, 5), new Vector2(0.7f, 1.5f) })
                    for (int a = 0; a < 16; a++)
                    {
                        corps.enabled = false;
                        elias.transform.position = Monde(d.x, d.x < 1 ? -1.45f : 0.05f, d.y);
                        corps.enabled = true;
                        Vector3 dir = Quaternion.Euler(0, a * 22.5f, 0) * Vector3.forward;
                        for (int i = 0; i < 200; i++) corps.Move(dir * 0.05f + Vector3.down * 0.05f);
                        Vector3 p = Place;
                        bool escalier = p.x < 4.5f && p.z < 3;
                        // Par l'escalier, il peut arriver dans le rez-de-chaussée.
                        if (p.y < -2.9f && p.y > -3.05f && p.x > -2.3f && p.x < 15.7f && p.z > -4.9f && p.z < 3) continue;
                        Assert.IsTrue(p.x > 0 && p.x < 13 && p.z > 0.1f && p.z < 12 && p.y < 0.3f && p.y > (escalier ? -3.05f : -0.05f),
                            $"départ {d}, direction {a * 22.5f}°, taille {taille} : arrivé en {p}");
                    }
            }
            yield break;
        }

        // Coincé entre deux meubles, Elias ne doit pas rester perché sur leur bord. Joué avec la vraie touche.
        [UnityTest, Timeout(120000)]
        public IEnumerator Elias_Ne_Reste_Pas_Perche_Dans_Un_Coin()
        {
            Camera.main.enabled = false;
            int perches = 0;
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            for (int z = 0; z <= 10; z++)
                for (int angle = 40; angle <= 140; angle += 5)
                {
                    elias.Placer(Monde(10.6f, 0.05f, 9.2f + z * 0.07f), angle, false);
                    for (int i = 0; i < 55; i++) yield return null;
                    if (Place.y > 0.1f) perches++;
                }
            Debug.Log("DIAG perché dans le coin : " + perches + " sur 231");
            Assert.AreEqual(0, perches);
        }

        // Les objets créés dans Blender tiennent dans les cubes validés, qui servent encore aux collisions.
        [UnityTest]
        public IEnumerator Les_Objets_Gardent_Les_Proportions()
        {
            var paires = new (string modele, string[] cubes)[]
            {
                ("Canape", new[] { "Canapé", "Dossier du canapé" }), ("TableBasse", new[] { "Table basse" }), ("BureauMoka", new[] { "Bureau de Moka" }), ("Moka", new[] { "Moka" }), ("Chaise", new[] { "Chaise de Moka" }),
                ("Telephone", new[] { "Téléphone" }), ("PorteElias", new[] { "Porte d'Elias" }), ("PorteHelene", new[] { "Porte d'Hélène" }), ("FondPenderie", new[] { "Penderie, fond" }), ("PriseReseau", new[] { "Prise réseau" }), ("Radio", new[] { "Radio" }), ("Lampe", new[] { "Lampe" }), ("Plante", new[] { "Plante" }), ("MurEnquete", new[] { "Mur d'enquête" }),
                ("Penderie", new[] { "Penderie, côté gauche", "Penderie, côté droit", "Penderie, dessus" }), ("MeubleEntree", new[] { "Meuble de l'entrée" }), ("Interphone", new[] { "Interphone" }),
                ("PlanTravailHaut", new[] { "Plan de travail, haut" }), ("PlanTravailGauche", new[] { "Plan de travail, gauche" }), ("TableCuisine", new[] { "Table de la cuisine" }),
                ("ArmoireElias", new[] { "Armoire d'Elias" }), ("LitElias", new[] { "Lit d'Elias", "Oreiller d'Elias" }), ("BureauElias", new[] { "Bureau d'Elias" }),
                ("Bibliotheque", new[] { "Bibliothèque" }), ("LitHelene", new[] { "Lit d'Hélène", "Oreiller d'Hélène" }), ("Chevet", new[] { "Chevet d'Hélène" }), ("CommodeHelene", new[] { "Commode d'Hélène" }),
                ("Lavabo", new[] { "Lavabo" }), ("Baignoire", new[] { "Baignoire" }),
                ("Ascenseur", new[] { "Ascenseur" }),
                ("BureauAtelier", new[] { "Bureau de l'atelier" }), ("Ordinateur", new[] { "Ordinateur" }), ("MeubleAtelier", new[] { "Petit meuble de l'atelier" }),
            };
            // Toutes les erreurs d'un coup, pas seulement la première.
            var erreurs = new List<string>();
            foreach (var (modele, cubes) in paires)
            {
                // Une porte retirée n'a plus de taille.
                if (!Objet(modele).gameObject.activeInHierarchy) continue;
                var place = racine.Find("Meubles/" + cubes[0]).GetComponent<Collider>().bounds;
                foreach (string cube in cubes)
                {
                    var objet = racine.Find("Meubles/" + cube);
                    Assert.IsNull(objet.GetComponent<Renderer>(), cube + " doit être invisible");
                    place.Encapsulate(objet.GetComponent<Collider>().bounds);
                }
                // L'écran relevé dépasse du cube, qui ne marquait que la place de l'ordinateur.
                if (modele == "Ordinateur") place.max += Vector3.up * 0.25f;
                var vu = Objet(modele).GetComponentInChildren<Renderer>().bounds;
                Debug.Log($"DIAG {modele} : {vu.size:F2} dans {place.size:F2}");
                if (Mathf.Abs(place.min.y - vu.min.y) > 0.02f) erreurs.Add($"{modele} ne touche pas son support : {vu.min.y - place.min.y:F3}");
                place.Expand(0.04f);
                if (!place.Contains(vu.min) || !place.Contains(vu.max)) erreurs.Add($"{modele} dépasse : {vu.min - place.min:F3} {place.max - vu.max:F3}");
            }
            Assert.IsEmpty(erreurs, string.Join("\n", erreurs));
            foreach (var rendu in racine.GetComponentsInChildren<MeshRenderer>())
                if (rendu.GetComponentInParent<Transform>().parent.name.EndsWith("objets"))
                    foreach (var mat in rendu.sharedMaterials) StringAssert.Contains("Universal Render Pipeline", mat.shader.name, rendu.name);
            yield break;
        }

        // Les objets d'une pièce sont rangés dans « Salon, objets », « Entrée, objets »…
        Transform Objet(string modele)
        {
            foreach (Transform piece in racine)
                if (piece.name.EndsWith(", objets") && piece.Find(modele) is { } objet) return objet;
            Assert.Fail(modele + " introuvable");
            return null;
        }

        // ---------- Réveil de Moka ----------

        VisualElement Affichage => GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().rootVisualElement;
        string Invite => Affichage.Q("invite").resolvedStyle.display == DisplayStyle.None ? null : Affichage.Q<Label>("invite").text;
        Lampes Groupe(string nom) => racine.GetComponentsInChildren<Lampes>().Single(l => l.name == nom);

        IEnumerator Appuyer(Key touche)
        {
            InputSystem.QueueStateEvent(clavier, new KeyboardState(touche));
            yield return null;
            yield return null;
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return null;
            yield return null;
        }

        // Regard vers le bas avec la vraie souris.
        IEnumerator Baisser(float degres)
        {
            InputSystem.QueueStateEvent(souris, new MouseState { delta = new Vector2(0, -degres * 10) });
            yield return null;
            InputSystem.QueueStateEvent(souris, new MouseState());
            yield return null;
            Assert.AreEqual(0f, Mathf.DeltaAngle(degres, Camera.main.transform.localEulerAngles.x), 1f);
        }

        IEnumerator Attendre(int images) { for (int i = 0; i < images; i++) yield return null; }

        IEnumerator Jusqua(System.Func<bool> condition, float max, string quoi)
        {
            float fin = Time.time + max;
            while (!condition() && Time.time < fin) yield return null;
            Assert.IsTrue(condition(), quoi + " : pas arrivé en " + max + " s");
        }

        [UnityTest]
        public IEnumerator Au_Depart_Seul_Le_Voyant_De_Moka_Clignote()
        {
            Assert.IsNull(Affichage.Q<Label>("alerteTexte").resolvedStyle.display == DisplayStyle.Flex && Affichage.Q("alerte").resolvedStyle.display == DisplayStyle.Flex ? "" : null, "pas de bandeau d'alerte");
            Assert.AreEqual(DisplayStyle.None, Affichage.Q("voile").resolvedStyle.display);
            var voyant = Groupe("Voyant de Moka");
            int allume = 0, changements = 0;
            bool avant = voyant.Puissance > 0;
            for (int i = 0; i < 60 * 8; i++)
            {
                yield return null;
                bool brille = voyant.Puissance > 0;
                if (brille) allume++;
                if (brille != avant) changements++;
                avant = brille;
                foreach (var lumiere in racine.GetComponentsInChildren<Light>())
                    if (lumiere.enabled && lumiere.name != "Lueur du voyant") Assert.AreEqual("Palier, objets", lumiere.transform.parent.name, lumiere.name);
            }
            Assert.That(changements, Is.InRange(9, 11), "un clignotement toutes les 1,6 s");
            Assert.That(allume, Is.InRange(70, 110));
            // Aucun autre objet ne brille : ni écran, ni abat-jour, ni câble.
            var bloc = new MaterialPropertyBlock();
            foreach (var rendu in racine.GetComponentsInChildren<MeshRenderer>())
            {
                if (!rendu.enabled || rendu.name.StartsWith("Ville") || rendu.name == "MokaVoyant" || rendu.transform.parent.name == "Palier, objets") continue;
                for (int i = 0; i < rendu.sharedMaterials.Length; i++)
                {
                    if (!rendu.sharedMaterials[i].IsKeywordEnabled("_EMISSION")) continue;
                    rendu.GetPropertyBlock(bloc, i);
                    Assert.IsTrue(bloc.HasColor("_EmissionColor") && bloc.GetColor("_EmissionColor").maxColorComponent == 0f, rendu.name + " brille");
                }
            }
            Assert.IsFalse(GameObject.Find("Image de Moka").GetComponent<Renderer>().enabled);

            // Pas encore de téléphone, ni d'ordinateur.
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            yield return Appuyer(Key.T);
            Assert.IsNull(interfaces.Ouvert);
            yield return Appuyer(Key.O);
            Assert.IsNull(interfaces.Ouvert);
            StringAssert.DoesNotContain("téléphone", Affichage.Q<Label>("aide").text);
            elias.Placer(Monde(7.1f, 0.05f, 10.5f), 0, false);
            yield return Baisser(50);
            yield return null; yield return null;
            Assert.IsFalse(Object.FindAnyObjectByType<TelephonePose>().Appelle);
            Assert.IsNull(Invite, "le téléphone ne se prend pas avant d'avoir allumé Moka");
        }

        [UnityTest]
        public IEnumerator On_S_Assoit_Moka_S_Allume_Puis_On_Prend_Le_Telephone()
        {
            var moka = Object.FindAnyObjectByType<Moka>();
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            elias.Placer(Monde(6.5f, 0.05f, 6), 0, false);
            yield return null; yield return null;
            Assert.IsNull(Invite, "trop loin");
            elias.Placer(Monde(6.7f, 0.05f, 9.85f), 340, false);
            yield return null; yield return null; yield return null;
            StringAssert.Contains("asseoir", Invite);
            Vector3 debout = elias.transform.position;
            yield return Baisser(12);
            Vector3 regard = Camera.main.transform.forward;

            yield return Appuyer(Key.E);
            Assert.IsTrue(elias.EstAssis);
            yield return Jusqua(() => elias.Installe, 2, "assis");
            Vector3 yeux = racine.InverseTransformPoint(Camera.main.transform.position);
            Assert.AreEqual(1.22f, yeux.y, 0.02f);
            Assert.AreEqual(10.5f, yeux.z, 0.02f);
            // Rien ne démarre sans Entrée. On peut aussi se relever sans l'allumer.
            for (int i = 0; i < 120; i++) yield return null;
            Assert.IsFalse(moka.Demarre || moka.Allume);
            Assert.AreEqual("Entrée allumer Moka  ·  E se lever", Invite);
            yield return Appuyer(Key.E);
            yield return Jusqua(() => !elias.EstAssis, 2, "relevé sans allumer");
            Assert.Less(Vector3.Angle(regard, Camera.main.transform.forward), 1f, "le regard revient comme avant");
            yield return null;
            Assert.AreEqual("E s’asseoir", Invite);
            yield return Appuyer(Key.Enter);
            Assert.IsFalse(moka.Demarre, "debout, Entrée ne fait rien");
            yield return Appuyer(Key.E);
            yield return Jusqua(() => elias.Installe, 2, "assis");
            yield return null;
            yield return Appuyer(Key.Enter);
            Assert.IsTrue(moka.Demarre);
            // On ne se lève pas et on ne marche pas pendant le démarrage.
            yield return Appuyer(Key.E);
            yield return Appuyer(Key.W);
            Assert.IsTrue(elias.Installe && moka.Demarre);
            Assert.AreEqual("Entrée passer", Invite);

            var ordre = new[] { "Lampes de l'entrée", "Lampes de la cuisine", "Lampes de la chambre d'Elias", "Lampes de la chambre d'Hélène", "Lampes de la salle de bain" }.Select(Groupe).ToArray();
            float debut = Time.time;
            yield return Jusqua(() => ordre[0].Puissance > 0, 25, "première lampe");
            Assert.AreEqual(0, ordre[1].Puissance, "les lampes s'allument une par une");
            // La pause arrête tout.
            yield return Appuyer(Key.Backquote);
            int lignes = moka.Lignes.childCount;
            for (int i = 0; i < 120; i++) yield return null;
            Assert.AreEqual(lignes, moka.Lignes.childCount);
            yield return Appuyer(Key.Backquote);
            yield return Jusqua(() => !moka.Demarre, 30, "fin du démarrage");
            Debug.Log("DIAG démarrage : " + (Time.time - debut).ToString("0.0") + " s");
            yield return Jusqua(() => ordre.All(l => l.Puissance == 1), 3, "lampes allumées");
            Assert.AreEqual(0, Groupe("Lampe du salon").Puissance, "la lampe du salon attend light");
            string texte = string.Join("\n", moka.Lignes.Children().Select(l => ((Label)l).text));
            StringAssert.DoesNotContain("telier", texte);
            StringAssert.EndsWith("Moka est prêt.", texte);
            var dernier = moka.Lignes.Children().Last();
            Assert.LessOrEqual(dernier.worldBound.yMax, 300.5f, "dernière ligne coupée");
            Assert.LessOrEqual(moka.Lignes.Children().Max(l => l.worldBound.xMax), 390);

            yield return null;
            Assert.AreEqual("E se lever", Invite);
            // Le téléphone appelle : une vibration toutes les 3 secondes, visible depuis la chaise.
            var pose = Object.FindAnyObjectByType<TelephonePose>();
            Vector3 repos = racine.Find("Salon, objets/Telephone").localPosition;
            int coups = 0;
            for (int i = 0; i < 60 * 9; i++)
            {
                bool avant = pose.Vibre;
                yield return null;
                if (pose.Vibre && !avant) coups++;
                Assert.Less(Vector3.Distance(repos, pose.transform.localPosition), 0.006f);
            }
            Assert.IsTrue(pose.Appelle);
            Assert.That(coups, Is.InRange(2, 4));
            Assert.AreEqual(1, Groupe("Appel du téléphone").Puissance);
            // Mesuré en 16:9 : la fenêtre des tests est plus étroite qu'un écran de PC.
            Debug.Log("Format de la fenêtre des tests : " + Camera.main.aspect);
            Camera.main.aspect = 16f / 9f;
            Vector3 aLEcran = Camera.main.WorldToViewportPoint(pose.transform.position);
            Camera.main.ResetAspect();
            Debug.Log("Téléphone vu depuis la chaise : " + aLEcran);
            Assert.IsTrue(aLEcran.z > 0 && aLEcran.x > 0 && aLEcran.x < 1 && aLEcran.y > 0 && aLEcran.y < 1, "téléphone hors de la vue : " + aLEcran);
            yield return Appuyer(Key.E);
            yield return Jusqua(() => !elias.EstAssis, 2, "debout");
            Assert.Less(Vector3.Distance(debout, elias.transform.position), 0.05f);
            Assert.AreEqual(1.65f, Camera.main.transform.localPosition.y, 0.01f);
            Assert.IsNull(interfaces.Ouvert);

            // Le téléphone : à prendre avec E, puis à sortir avec T.
            yield return Appuyer(Key.T);
            Assert.IsNull(interfaces.Ouvert);
            elias.Placer(Monde(7.1f, 0.05f, 10.5f), 0, false);
            yield return Baisser(50);
            yield return null; yield return null; yield return null;
            StringAssert.Contains("prendre le téléphone", Invite);
            yield return Appuyer(Key.E);
            Assert.IsTrue(piratage.ATelephone);
            Assert.IsFalse(piratage.AOrdinateur);
            Assert.IsNull(racine.GetComponentInChildren<TelephonePose>());
            Assert.AreEqual(0, Groupe("Appel du téléphone").Puissance);
            StringAssert.Contains("téléphone", Affichage.Q<Label>("aide").text);
            StringAssert.DoesNotContain("ordinateur", Affichage.Q<Label>("aide").text);
            yield return Appuyer(Key.T);
            Assert.IsNotNull(interfaces.Ouvert);
            Assert.IsFalse(interfaces.Ouvert.Racine.Query<Label>().ToList().Any(l => l.resolvedStyle.display != DisplayStyle.None && l.text.ToLower().Contains("atelier")));
            yield return Appuyer(Key.T);
            Assert.IsNull(interfaces.Ouvert);

            // On peut se rasseoir : Moka reste allumé et le texte ne recommence pas.
            elias.Placer(Monde(6.7f, 0.05f, 9.85f), 340, false);
            yield return null; yield return null; yield return null;
            int total = moka.Lignes.childCount;
            yield return Appuyer(Key.E);
            yield return Jusqua(() => elias.Installe, 2, "assis de nouveau");
            Assert.IsFalse(moka.Demarre);
            Assert.AreEqual(total, moka.Lignes.childCount);
            yield return Appuyer(Key.E);
            yield return Jusqua(() => !elias.EstAssis, 2, "debout de nouveau");
        }

        [UnityTest]
        public IEnumerator Entree_Passe_Le_Demarrage_Sans_Rien_Oublier()
        {
            var moka = Object.FindAnyObjectByType<Moka>();
            moka.Utiliser();
            yield return Jusqua(() => elias.Installe, 3, "assis");
            yield return Appuyer(Key.Enter);
            Assert.IsTrue(moka.Demarre);
            yield return Attendre(90);
            Assert.IsTrue(moka.Demarre);
            Assert.AreEqual("Entrée passer", Invite);
            yield return Appuyer(Key.Enter);
            yield return Jusqua(() => !moka.Demarre, 0.5f, "passé");
            Assert.IsTrue(moka.Allume);
            // Même résultat que sans passer : tout le texte, et toutes les lampes sauf celle du salon.
            var lignes = moka.Lignes.Children().Select(l => ((Label)l).text).ToArray();
            Assert.AreEqual(17, lignes.Length);
            Assert.AreEqual("MOKA", lignes[0]);
            Assert.AreEqual("Moka est prêt.", lignes.Last());
            yield return Attendre(120);
            foreach (string nom in new[] { "Lampes de l'entrée", "Lampes de la cuisine", "Lampes de la chambre d'Elias", "Lampes de la chambre d'Hélène", "Lampes de la salle de bain", "Appareils du salon" })
                Assert.AreEqual(1, Groupe(nom).Puissance, nom);
            Assert.AreEqual(0, Groupe("Lampe du salon").Puissance);
            Assert.AreEqual("E se lever", Invite);
        }

        [UnityTest]
        public IEnumerator Moka_Parle_Une_Fois_Et_Aide_Si_On_Le_Demande()
        {
            var moka = Object.FindAnyObjectByType<Moka>();
            var voix = Object.FindAnyObjectByType<VoixMoka>();
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            var porte = Appareil("P-02").GetComponent<PorteBattante>();
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            string Texte() => Affichage.Q("voix").resolvedStyle.display == DisplayStyle.None ? null : Affichage.Q<Label>("voixTexte").text;
            string Aide() => Affichage.Q<Label>("aide").text;
            // Moka compte en temps réel, pas en images.
            IEnumerator Reel(System.Func<bool> condition, float max)
            {
                float fin = Time.unscaledTime + max;
                while (!condition() && Time.unscaledTime < fin) yield return null;
            }
            IEnumerator Dit(string phrase)
            {
                yield return Reel(() => Texte() == phrase, 2);
                yield return null;
                Assert.AreEqual(phrase, Texte());
                var bande = Affichage.Q("voix").worldBound;
                Assert.IsTrue(bande.xMin >= 0 && bande.xMax <= Affichage.worldBound.xMax && (Affichage.Q("voix").parent.ClassListContains("voix-ordi") || Affichage.Q("voix").ClassListContains("voix-ordi") ? bande.yMin > 800 && bande.yMax <= Affichage.worldBound.yMax : bande.yMax < 110), "bandeau mal placé : " + bande);
                Assert.IsFalse(But != null && bande.Overlaps(Affichage.Q("objectif").worldBound), "bandeau sur l'objectif : " + bande);
            }
            IEnumerator Silence() { yield return Reel(() => Texte() == null, 12); Assert.IsNull(Texte(), "il ne s'arrête pas"); yield return Reel(() => false, 1.2f); Assert.IsNull(Texte(), "il répète"); }
            IEnumerator Indice(string phrase)
            {
                StringAssert.Contains("H indice", Aide());
                yield return Appuyer(Key.H);
                yield return null;
                Assert.AreEqual(phrase, Texte());
            }
            IEnumerator Prendre(string nom) => PrendreAvecTexte(nom);

            Object.FindAnyObjectByType<Piratage>().PrendreCle();
            Object.FindAnyObjectByType<PorteACle>().Utiliser();
            yield return null; yield return null;
            StringAssert.Contains("Allume Moka", But);
            // Éteint, il ne dit rien et n'aide pas.
            yield return Appuyer(Key.H);
            yield return Reel(() => false, 1.2f);
            Assert.IsNull(Texte());
            StringAssert.DoesNotContain("indice", Aide());
            moka.Utiliser();
            yield return Jusqua(() => elias.Installe, 3, "assis");
            moka.Valider();
            yield return Attendre(30);
            yield return Attendre(300);
            Assert.IsFalse(voix.AUnIndice, "il aide pendant qu'il démarre");
            yield return Prendre("moka-passer");
            moka.Valider();
            yield return Jusqua(() => !moka.Demarre, 1, "prêt");
            yield return Reel(() => false, 1.2f);
            Assert.IsNull(Texte());
            Assert.AreEqual("Prends ton téléphone, à côté de Moka.", But);
            yield return Indice("Prends le téléphone, juste à côté de moi.");
            moka.Utiliser();
            yield return Jusqua(() => !elias.EstAssis, 3, "debout");

            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            yield return Dit("Lance scan : il trouve les appareils autour de toi.");
            yield return Prendre("moka-telephone");
            yield return Silence();
            // La pause l'arrête, et H ne marche pas.
            yield return Appuyer(Key.Backquote);
            yield return Appuyer(Key.H);
            Assert.IsNull(Texte());
            yield return Appuyer(Key.Backquote);
            Assert.AreEqual("Trouve l’ordinateur d’Hélène.", But);
            yield return Indice("Sors le téléphone et lance un scan.");
            // Le but est l'ordinateur : un deuxième appui en parle, un troisième revient.
            yield return Indice("Hélène range toujours son ordinateur au chaud, derrière les manteaux.");
            yield return Indice("Sors le téléphone et lance un scan.");
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return null;
            yield return Appuyer(Key.T);
            yield return Silence();
            piratage.Executer("scan", Outil.Telephone);
            yield return Dit("light allume et éteint. Essaie la lampe du salon.");
            yield return Attendre(30);
            yield return Prendre("moka-scan");
            yield return Indice("Choisis la lampe sur le plan.");
            yield return Indice("Hélène range toujours son ordinateur au chaud, derrière les manteaux.");
            yield return Appuyer(Key.T);
            // Une action rapide coupe la phrase d'avant. Ensuite, il laisse chercher.
            piratage.Executer("light salon on", Outil.Telephone);
            yield return Reel(() => false, 1.2f);
            Assert.IsNull(Texte());
            piratage.Executer("light salon off", Outil.Telephone);
            yield return Indice("Hélène range toujours son ordinateur au chaud, derrière les manteaux.");
            // Même là où le téléphone n'a plus de signal.
            elias.Placer(Monde(8.1f, 0.05f, 2), 0, false);
            yield return Silence();
            yield return Indice("Hélène range toujours son ordinateur au chaud, derrière les manteaux.");
            Object.FindAnyObjectByType<OrdinateurPose>(FindObjectsInactive.Include).Utiliser();
            yield return Dit("Il lui faut un câble. Il y a une prise réseau dans le salon.");
            Assert.AreEqual("Ouvre la porte de ta chambre avec l’ordinateur.", But);
            yield return Indice("La prise est à droite de mon bureau.");

            elias.Placer(Monde(8.5f, 0.05f, 10.8f), 0, false);
            yield return Appuyer(Key.O);
            piratage.Brancher();
            yield return Dit("info montre ce qui est relié à quoi.");
            yield return Prendre("moka-cable");
            yield return Indice("Regarde à quoi ta porte est reliée.");
            piratage.Debrancher();
            piratage.Brancher();
            yield return Silence();
            piratage.Executer("info p-02", Outil.Ordinateur);
            yield return Dit("read ouvre un message. J’en garde un vieux.");
            yield return Indice("Choisis-moi sur le plan.");
            piratage.Executer("read elias.txt", Outil.Ordinateur);
            yield return Dit("login demande un code. Je ne l’ai pas.");
            yield return Indice("La photo est sur la table de la cuisine.");
            piratage.RetenirCode(porte);
            yield return null; yield return null;
            Assert.IsNull(Texte());
            yield return Indice("Tu as le code. Rebranche-toi et choisis ta porte.");
            piratage.Executer("login p-02 1406", Outil.Ordinateur);
            yield return Dit("door ouvre la porte.");
            yield return Indice("Choisis ta porte, puis ouvre-la.");
            piratage.Executer("door 02 open", Outil.Ordinateur);
            yield return Dit("Ta chambre. Rien n’a bougé.");
            StringAssert.DoesNotContain("indice", Aide());
            yield return Silence();
            yield return Reel(() => Texte() != null, 6);
            yield return Dit("Je capte un signal. C’est Hélène. Il vient du Cœur.");
            yield return Prendre("moka-signal");
            yield return Silence();
            Assert.IsTrue(Object.FindAnyObjectByType<TableauEnquete>().Eclaire);
            yield return Indice("Hélène rangeait son vieux badge dans la salle de bain.");
            Trouver("badge").Utiliser();
            Trouver("badge").Utiliser();
            yield return Indice("Va au tableau du salon et épingle ce que tu as trouvé.");
            Trouver("cassette").Utiliser();
            Trouver("cassette").Utiliser();
            yield return Dit("Une cassette ! Mon lecteur est à gauche de mon écran.");
            yield return Indice("Mets la cassette dans mon lecteur, à gauche de mon écran.");
        }

        [UnityTest]
        public IEnumerator La_Chambre_D_Helene_Reste_Verrouillee()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var porte = Objet("PorteHelene");
            Vector3 place = porte.position;
            elias.Placer(Monde(6.4f, 0.05f, 9.9f), 90, false);
            yield return Attendre(4);
            Assert.IsNull(Invite, "affiché de trop loin");
            elias.Placer(Monde(8.3f, 0.05f, 9.9f), 90, false);
            yield return Attendre(4);
            Assert.AreEqual("Verrouillée", Invite);
            yield return Appuyer(Key.E);
            yield return Attendre(60);
            Assert.AreEqual(place, porte.position);
            // On ne passe pas, même en poussant.
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Attendre(90);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return null;
            Assert.Less(racine.InverseTransformPoint(elias.transform.position).x, 8.95f, "passé à travers");
            // Dos à la porte, plus rien. Et ce n'est pas un appareil à pirater.
            elias.Placer(Monde(8.3f, 0.05f, 9.9f), 270, false);
            yield return Attendre(4);
            Assert.IsNull(Invite);
            CollectionAssert.AreEquivalent(new[] { "P-02", "P-03" }, piratage.Appareils.Where(a => a.GetComponentInChildren<PorteCode>() != null).Select(a => a.Id));
        }

        // ---------- Premiers hacks ----------

        [UnityTest]
        public IEnumerator Scan_Trouve_Les_Appareils_Et_Les_Commandes_Agissent()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var radio = Object.FindAnyObjectByType<Radio>();
            var lampe = Groupe("Lampe du salon");
            void Dire(string commande, bool reussie, string texte)
            {
                var r = piratage.Executer(commande, Outil.Telephone);
                Assert.AreEqual(texte, r.Texte);
                Assert.AreEqual(reussie, r.Reussie, commande);
            }
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return null;

            // Rien avant scan.
            var ici = piratage.Appareils.Where(a => a.Reseau == Reseau.Public && piratage.EtageDe(a) == piratage.Plan).ToArray();
            CollectionAssert.AreEquivalent(new[] { "LAM-01", "LAM-02", "LAM-03", "LAM-04", "LAM-05", "LAM-06", "LAM-07", "RAD-01", "INT-01", "FOU-01", "HOT-01" }, ici.Select(a => a.Id));
            Assert.IsFalse(piratage.AccesA(piratage.Appareils.Single(a => a.Id == "P-02"), Outil.Telephone).Visible, "le téléphone ne voit pas le réseau privé");
            Assert.IsTrue(piratage.Appareils.All(a => !piratage.AccesA(a, Outil.Telephone).Utilisable));
            Dire("light salon on", false, "LAM-01 : pas encore détecté");
            Dire("scan", true, "11 appareils trouvés");
            Assert.IsTrue(ici.All(a => piratage.AccesA(a, Outil.Telephone).Utilisable));
            foreach (string mot in new[] { "info LAM-01", "door 1 open", "link", "power off", "read note" }) Dire(mot, false, mot.Split(' ')[0] + " : pas encore disponible");

            // La lampe reste comme on la laisse.
            Dire("light", false, "écris : light salon off, ou on");
            Dire("light salon on", true, "zone salon allumée");
            for (int i = 0; i < 60 * 20; i++) yield return null;
            Assert.AreEqual(1, lampe.Puissance);
            Dire("light salon off", true, "zone salon éteinte");
            for (int i = 0; i < 60 * 20; i++) yield return null;
            Assert.AreEqual(0, lampe.Puissance);

            // L'interphone bipe quatre secondes.
            var interphone = Appareil("INT-01").GetComponent<Sonnerie>();
            Dire("ring INT-01", true, "INT-01 sonne");
            Assert.AreEqual(4, interphone.Restante, 0.05f);
            for (int i = 0; i < 60 * 5; i++) yield return null;
            Assert.AreEqual(0, interphone.Restante);

            // La radio s'allume et se coupe avec la même commande.
            var son = radio.GetComponent<AudioSource>();
            Assert.IsFalse(son.isPlaying);
            Dire("ring RAD-01", true, "la radio joue");
            yield return null; yield return null;
            Assert.IsTrue(radio.Allumee);
            Assert.IsNotNull(son.clip);
            Dire("ring RAD-01", true, "la radio est coupée");
            yield return null;
            Assert.IsFalse(son.isPlaying);
            Dire("ring LAM-01", false, "ring marche avec un appareil qui fait du bruit");
        }

        [UnityTest]
        public IEnumerator Chaque_Lumiere_S_Eteint_Seule()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            var champ = typeof(Eclairage).GetField("lampes", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance);
            Lampes De(Eclairage e) => (Lampes)champ.GetValue(e);
            foreach (var (place, zones) in new[] { (Monde(6.6f, 0.05f, 7), new[] { "salon", "entree", "cuisine", "elias", "helene", "bain", "palier" }), (new Vector3(7.6f, 0.05f, 3.6f), new[] { "couloir", "velos", "poubelles" }) })
            {
                elias.Placer(place, 0, false);
                yield return null;
                Assert.IsTrue(piratage.Executer("scan", Outil.Telephone).Reussie);
                var toutes = Object.FindObjectsByType<Eclairage>();
                foreach (string zone in zones)
                {
                    var r = piratage.Executer($"light {zone} on", Outil.Telephone);
                    Assert.IsTrue(r.Reussie, zone + " : " + r.Texte);
                }
                yield return Attendre(90);
                foreach (string zone in zones)
                {
                    var avant = toutes.ToDictionary(e => e, e => De(e).Allume);
                    piratage.Executer($"light {zone} off", Outil.Telephone);
                    yield return Attendre(90);
                    foreach (var e in toutes) Assert.AreEqual(e.Zone == zone ? 0 : avant[e] ? 1 : 0, De(e).Puissance, 0.001f, $"{e.Zone} quand {zone} s'éteint");
                    piratage.Executer($"light {zone} on", Outil.Telephone);
                    yield return Attendre(90);
                }
            }
        }

        // ---------- Deux étages ----------

        [UnityTest]
        public IEnumerator Scan_Trouve_Seulement_L_Etage_D_Elias_Et_Le_Bouton_Change_D_Etage()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            PlanNiveau haut = piratage.Plans.Single(p => p.hauteur > 1), bas = piratage.Plans.Single(p => p.hauteur < 1);
            IEnumerator Aller(Vector3 place) { elias.Placer(place, 0, false); yield return Attendre(3); }

            yield return Aller(Monde(6.6f, 0.05f, 7));
            Assert.AreEqual("11 appareils trouvés", piratage.Executer("scan", Outil.Telephone).Texte);
            Assert.IsTrue(piratage.Appareils.Where(a => piratage.EtageDe(a) == bas).All(a => !piratage.EstTrouve(a)), "rien d'en bas");
            yield return Appuyer(Key.T);
            yield return Attendre(3);
            var ecran = interfaces.Ouvert;
            var onglets = ecran.Racine.Q("etages").Children().ToArray();
            CollectionAssert.AreEqual(new[] { "Appartement", "Rez-de-chaussée" }, onglets.Select(o => o.Q<Label>().text));
            bool Vu(int i) => onglets[i].ClassListContains("etage-vu");
            bool Ici(int i) => onglets[i].Q(className: "etage-ici").resolvedStyle.display == DisplayStyle.Flex;
            Assert.IsTrue(Vu(0) && Ici(0) && !Vu(1) && !Ici(1));
            void Cliquer(int i) { using var e = PointerDownEvent.GetPooled(); e.target = onglets[i]; onglets[i].SendEvent(e); }
            Cliquer(1);
            yield return Attendre(3);
            Assert.AreEqual(bas, ecran.Plan.Etage);
            Assert.IsTrue(Vu(1) && Ici(0) && !Ici(1), "on voit le bas, Elias reste en haut");
            // D'en haut, un appareil du bas ne propose pas de scan inutile.
            ecran.Plan.Choisir(Appareil("ASC-01"), false);
            yield return Attendre(3);
            Assert.AreEqual("pas détecté, autre étage", ecran.Racine.Q<Label>("etat").text);
            Assert.AreEqual("À scanner depuis son étage", ecran.Racine.Q<Label>("agirTexte").text);
            ecran.Proposer("scan");
            yield return Jusqua(() => !ecran.Occupe, 5, "scan");
            Assert.AreEqual(haut, ecran.Plan.Etage, "scan ramène à l'étage d'Elias");
            Cliquer(1);
            Cliquer(0);
            yield return Attendre(3);
            Assert.AreEqual(haut, ecran.Plan.Etage);
            Assert.IsNull(ecran.Plan.Selection);

            // Au bout du local, à plus de 12 m : scan trouve tout l'étage, mais il faut s'approcher pour s'en servir.
            yield return Aller(new Vector3(16.6f, 0.05f, 3.6f));
            Assert.AreEqual(bas, ecran.Plan.Etage, "le plan suit Elias");
            Assert.AreEqual("5 appareils trouvés", piratage.Executer("scan", Outil.Telephone).Texte);
            Assert.AreEqual("trop loin, 17 m", piratage.AccesA(Appareil("INT-02"), Outil.Telephone).Etat);
            Assert.IsFalse(piratage.AccesA(Appareil("P-03"), Outil.Telephone).Visible, "privé");
            Assert.IsFalse(piratage.AccesA(Appareil("LAM-14"), Outil.Telephone).Visible, "privé");
            // La pièce au-dessus des vélos ne change rien ici : ce serait un indice.
            foreach (var place in new[] { new Vector3(11.5f, 0.05f, 6.3f), new Vector3(10, 0.05f, 6.6f), new Vector3(7.6f, 0.05f, 6.5f) })
            {
                yield return Aller(place);
                Assert.AreEqual(1, piratage.Signal, "signal en " + place);
                Assert.AreEqual("5 appareils trouvés", piratage.Executer("scan", Outil.Telephone).Texte);
                Assert.IsTrue(piratage.AccesA(Appareil("LAM-12"), Outil.Telephone).Utilisable);
            }
            Assert.AreEqual("ASC-01 sonne", piratage.Executer("ring ASC-01", Outil.Telephone).Texte);

            // Dans l'escalier, le plan change à mi-hauteur.
            yield return Aller(new Vector3(3, 1.55f, 7.1f));
            Assert.AreEqual(haut, ecran.Plan.Etage);
        }

        // Branche la prise du salon et apprend toutes les commandes, comme dans l'appartement.
        IEnumerator Apprendre(Piratage piratage)
        {
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            piratage.PrendreOrdinateur();
            elias.Placer(Monde(8.5f, 0.05f, 10.8f), 0, false);
            yield return Attendre(3);
            piratage.Brancher();
            foreach (string commande in new[] { "info mok-01", "read elias.txt", "login p-02 1406", "door 02 open" }) Assert.IsTrue(piratage.Executer(commande, Outil.Ordinateur).Reussie, commande);
            Assert.IsFalse(piratage.Connait("link"), "link s'apprend en bas");
            piratage.Debrancher();
        }

        [UnityTest]
        public IEnumerator Le_Reseau_Du_Local_Ouvre_La_Sortie_Par_Cable_Puis_Par_Link()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var porte = Appareil("P-03").GetComponent<PorteBattante>();
            Transform battant = porte.transform, cadenas = battant.Find("SortieCadenas"), vert = battant.Find("SortieCadenasOuvert");
            void Dire(string commande, Outil outil, bool reussie, string texte)
            {
                var r = piratage.Executer(commande, outil);
                Assert.AreEqual(texte, r.Texte);
                Assert.AreEqual(reussie, r.Reussie, commande);
            }
            // Sans touche ni code, la porte dit pourquoi elle reste fermée, mais seulement de près et de face.
            elias.Placer(new Vector3(4, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            Assert.IsNull(Invite, "affiché de trop loin");
            elias.Placer(new Vector3(0.9f, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            Assert.AreEqual("Verrouillée par le réseau", Invite);
            yield return PrendreAvecTexte("sortie-0-verrouillee");
            elias.Placer(new Vector3(0.9f, 0.05f, 3.6f), 90, false);
            yield return Attendre(3);
            Assert.IsNull(Invite, "dos à la porte");
            yield return Apprendre(piratage);
            elias.Placer(new Vector3(16.6f, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            Dire("scan", Outil.Ordinateur, false, "rien : branche le câble");
            piratage.Brancher();
            Assert.AreEqual(Reseau.RDC, piratage.PriseBranchee.Reseau);
            Dire("scan", Outil.Ordinateur, true, "3 appareils trouvés");
            Dire("info cpt-01", Outil.Ordinateur, true, "relié à : P-03, la sortie, et LAM-14, le néon");
            Dire("login p-03 1234", Outil.Ordinateur, false, "P-03 n’a pas de code");
            Assert.AreEqual("Fermée par le réseau. Pas de code.", piratage.Description(Appareil("P-03")));
            Assert.IsTrue(cadenas.GetComponentInChildren<Renderer>().enabled && !vert.GetComponentInChildren<Renderer>().enabled);
            Dire("door 3 open", Outil.Ordinateur, true, "P-03 ouverte, 3 s");
            Assert.IsTrue(piratage.PeutRelier, "ouvrir la sortie apprend link");
            yield return Attendre(70);
            Assert.IsTrue(vert.GetComponentInChildren<Renderer>().enabled && !cadenas.GetComponentInChildren<Renderer>().enabled);
            Assert.AreEqual(270, battant.eulerAngles.y, 1);
            // En courant tout droit, on arrive trop tard.
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            for (int i = 0; i < 60 * 12 && elias.transform.position.x > 0.7f; i++) yield return null;
            Assert.IsFalse(porte.Ouverte, "refermée avant qu'il arrive");
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.IsNull(piratage.PriseBranchee);
            Assert.IsFalse(piratage.AccesA(Appareil("P-03"), Outil.Telephone).Visible);

            elias.Placer(new Vector3(16.6f, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            piratage.Brancher();
            Assert.IsTrue(piratage.Executer("link", Outil.Ordinateur).Reussie);
            piratage.Debrancher();
            elias.Placer(new Vector3(0.9f, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            Dire("light local off", Outil.Telephone, true, "zone local éteinte");
            Dire("door 3 open", Outil.Telephone, true, "P-03 ouverte, 3 s");
            yield return Attendre(60);
            Assert.AreEqual(270, battant.eulerAngles.y, 1, "elle s'ouvre même si Elias est tout près");
            Assert.IsNull(Invite, "elle se dit verrouillée alors qu'elle est ouverte");
            elias.Placer(new Vector3(2, 0.05f, 3.6f), 270, false);
            yield return Attendre(300);
            Assert.IsFalse(porte.Ouverte);
            Assert.AreEqual(0, Mathf.DeltaAngle(0, battant.eulerAngles.y), 0.1f);
        }

        // Le bandeau n'est pas vu par la caméra : on dessine l'affichage à part, puis on l'ajoute à l'image.
        IEnumerator PrendreAvecTexte(string nom)
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) yield break;
            var image = new RenderTexture(1600, 900, 24);
            var vue = Camera.main != null ? Camera.main : Object.FindAnyObjectByType<TableauEnquete>().Vue;
            void Garder(string fin)
            {
                RenderTexture.active = image;
                var texture = new Texture2D(1600, 900, TextureFormat.RGBA32, false);
                texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
                File.WriteAllBytes(Path.Combine(dossier, nom + fin + ".png"), texture.EncodeToPNG());
                RenderTexture.active = null;
            }
            vue.targetTexture = image;
            yield return Attendre(2);
            vue.Render();
            Garder("-fond");
            vue.targetTexture = null;
            var panneau = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().panelSettings;
            panneau.targetTexture = image;
            panneau.clearColor = true;
            yield return Attendre(4);
            Garder("-texte");
            panneau.targetTexture = null;
            panneau.clearColor = false;
            yield return Attendre(2);
        }

        [Test]
        public void Tous_Les_Sons_Sont_Des_Fichiers()
        {
            int sons = 0;
            foreach (var objet in Object.FindObjectsByType<MonoBehaviour>(FindObjectsInactive.Include))
                foreach (var champ in objet.GetType().GetFields(System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance))
                {
                    if (champ.FieldType != typeof(AudioClip) || objet.GetType().Namespace != "Belhorizon") continue;
                    var clip = (AudioClip)champ.GetValue(objet);
                    Assert.IsTrue(clip, objet.name + " : pas de son pour " + champ.Name);
                    StringAssert.DoesNotContain("provisoire", clip.name);
                    sons++;
                }
            Assert.GreaterOrEqual(sons, 13);
        }

        [UnityTest]
        public IEnumerator Le_Four_Et_La_Hotte_Ventilent_Sans_Sonner()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            var four = Appareil("FOU-01").GetComponent<Ventilateur>();
            var hotte = Appareil("HOT-01").GetComponent<Ventilateur>();
            var lumiere = Groupe("Lumière du four allumée");
            elias.Placer(Monde(2.54f, 0.05f, 9.9f), 0, true);
            yield return Attendre(5);
            piratage.Executer("scan", Outil.Telephone);
            yield return PrendreAvecTexte("four-0-eteint");
            Assert.IsNull(racine.Find("Four et hotte/HotteVentilateur"), "la hotte n'a pas d'hélice");
            foreach (var (appareil, pales) in new[] { (four, "FourVentilateur"), (hotte, null) })
            {
                string id = appareil.GetComponent<Appareil>().Id;
                Assert.IsNull(appareil.GetComponent<Sonnerie>(), id + " ne sonne pas");
                var objet = pales != null ? racine.Find("Four et hotte/" + pales) : null;
                var son = appareil.GetComponent<AudioSource>();
                Quaternion avant = objet != null ? objet.rotation : default;
                yield return Attendre(20);
                Assert.IsTrue((objet == null || avant == objet.rotation) && !son.isPlaying, id + " arrêté au départ");
                Assert.AreEqual(id + " en marche", piratage.Executer("ring " + id, Outil.Telephone).Texte);
                yield return Attendre(90);
                Assert.AreEqual(1, appareil.Regime, 0.001f);
                if (objet != null)
                {
                    avant = objet.rotation;
                    yield return Attendre(3);
                    Assert.Greater(Quaternion.Angle(avant, objet.rotation), 20, id + " tourne");
                    Assert.IsFalse(son.isPlaying, id + " est muet");
                }
                else Assert.IsTrue(son.isPlaying && son.loop && son.volume > 0.02f && son.volume < 0.15f, id + " souffle doucement : " + son.volume);
                StringAssert.DoesNotContain("rrêt", piratage.Description(Appareil(id)));
            }
            Assert.Greater(lumiere.Puissance, 0);
            yield return PrendreAvecTexte("four-1-allume");
            elias.Placer(Monde(2.54f, 0.05f, 10.75f), 0, true);
            yield return Fixer(Monde(2.54f, 0.05f, 10.75f), Monde(2.54f, 0.42f, 11.7f));
            yield return PrendreAvecTexte("four-2-pres");
            Assert.AreEqual("FOU-01 à l’arrêt", piratage.Executer("ring FOU-01", Outil.Telephone).Texte);
            yield return Attendre(90);
            Assert.AreEqual(0, lumiere.Puissance);
            Assert.AreEqual(0, four.Regime);
            Assert.IsFalse(four.GetComponent<AudioSource>().isPlaying);
            Assert.IsTrue(hotte.Allume, "la hotte continue");
            // L'ascenseur a son propre son.
            Assert.AreNotEqual(Appareil("INT-02").GetComponent<AudioSource>().clip.name, Appareil("ASC-01").GetComponent<AudioSource>().clip.name);
        }

        // ---------- Départ dans le hall, clé et traces d'Hélène ----------

        string Pensee => Affichage.Q("pensee").resolvedStyle.display == DisplayStyle.None ? null : Affichage.Q<Label>("pensee").text;
        string But => Affichage.Q("objectif").resolvedStyle.display == DisplayStyle.None ? null : Affichage.Q<Label>("objectifTexte").text;

        // Elias debout ici, les yeux vers la cible, avec la vraie souris.
        IEnumerator Fixer(Vector3 pieds, Vector3 cible)
        {
            Vector3 vers = cible - (pieds + Vector3.up * 1.6f);
            elias.Placer(pieds, Quaternion.LookRotation(Vector3.ProjectOnPlane(vers, Vector3.up)).eulerAngles.y, false);
            yield return Baisser(-Mathf.Atan2(vers.y, new Vector2(vers.x, vers.z).magnitude) * Mathf.Rad2Deg);
            yield return Attendre(3);
        }

        IEnumerator Reel(System.Func<bool> condition, float max)
        {
            for (float fin = Time.realtimeSinceStartup + max; !condition() && Time.realtimeSinceStartup < fin;) yield return null;
        }

        [UnityTest]
        public IEnumerator On_Part_Du_Hall_On_Trouve_La_Cle_Et_On_Ouvre_L_Appartement()
        {
            Assert.Less(Vector3.Distance(depart, new Vector3(1.1f, 0, 3.6f)), 0.1f, "départ dans le hall");
            Assert.AreEqual(90, directionDepart, 1, "dos à la sortie");
            elias.Placer(depart, directionDepart, false);
            yield return Attendre(5);
            Assert.IsFalse(Object.FindAnyObjectByType<Interfaces>().Bloquees, "départ dans la zone de sortie");
            Assert.AreEqual("Trouve l’appartement. Il est à l’étage.", But);
            yield return Reel(() => Pensee != null, 4);
            StringAssert.Contains("le téléphone n’a pas sonné", Pensee);
            yield return Reel(() => Pensee == null, 10);
            yield return PrendreAvecTexte("hist-01-depart");

            // Sans la clé, la porte ne s'ouvre pas.
            var porte = Object.FindAnyObjectByType<PorteACle>();
            elias.Placer(Monde(5.5f, 0.05f, 2), 0, false);
            yield return Attendre(5);
            Assert.AreEqual("E ouvrir", Invite);
            yield return Appuyer(Key.E);
            Assert.AreEqual("Fermée à clé", Invite);
            StringAssert.Contains("boîtes aux lettres", But);
            yield return PrendreAvecTexte("hist-02-porte-fermee");
            IEnumerator Avance(int images)
            {
                InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
                yield return Attendre(images);
                InputSystem.QueueStateEvent(clavier, new KeyboardState());
                yield return Attendre(2);
            }
            yield return Avance(70);
            Assert.Less(Place.z, 2.95f, "traverse la porte fermée");

            // La clé, puis l'avis de colis au même endroit.
            var cle = Object.FindAnyObjectByType<CleAppartement>();
            yield return Fixer(new Vector3(3.12f, 0.05f, 4), cle.transform.position);
            Assert.AreEqual("E prendre la clé", Invite);
            yield return PrendreAvecTexte("hist-03-cle");
            yield return Appuyer(Key.E);
            Assert.IsFalse(cle.gameObject.activeInHierarchy);
            Assert.AreEqual("Ouvre la porte de l’appartement, à l’étage.", But);
            yield return Reel(() => Pensee != null, 3);
            Assert.AreEqual("Tout ce courrier… Et personne ne s’est inquiété ?", Pensee);
            yield return PrendreAvecTexte("hist-04-pensee");
            Assert.AreEqual("E regarder", Invite);
            // Il lit tout de suite : la pensée attend qu'il repose l'avis.
            yield return Appuyer(Key.E);
            StringAssert.Contains("Troisième passage", TexteLu);
            yield return SeLitDePres();
            yield return PrendreAvecTexte("hist-05-colis");
            yield return Reel(() => false, 7);
            yield return Appuyer(Key.E);
            yield return Attendre(3);
            Assert.IsFalse(Lit);
            Assert.AreEqual("Tout ce courrier… Et personne ne s’est inquiété ?", Pensee, "la pensée est perdue");
            yield return PrendreAvecTexte("hist-05b-pensee");
            yield return Reel(() => Pensee == null, 10);
            Assert.IsNull(Pensee, "la pensée reste affichée");

            // La porte s'ouvre et reste ouverte.
            elias.Placer(Monde(5.5f, 0.05f, 2), 0, false);
            yield return Attendre(5);
            Assert.AreEqual("E ouvrir avec la clé", Invite);
            yield return Appuyer(Key.E);
            object Champ(string nom) => typeof(PorteACle).GetField(nom, System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).GetValue(porte);
            AudioClip cles = (AudioClip)Champ("cles"), ouverture = (AudioClip)Champ("ouverture");
            Assert.IsTrue(cles && ouverture, "pas de son");
            Assert.Less(cles.length, (float)Champ("dureeCle") + 0.2f, "la porte bouge avant la fin du bruit des clés");
            yield return Jusqua(() => (float)Champ("temps") > (float)Champ("dureeCle") + 0.7f, 4, "porte à moitié ouverte");
            yield return PrendreAvecTexte("hist-06-porte-mi-ouverte");
            yield return Jusqua(() => porte.Ouverte, 4, "porte ouverte");
            yield return Attendre(3);
            Assert.IsNull(Invite);
            Assert.AreEqual("Trouve ce qui est arrivé à ta mère. Allume Moka, la vieille tour du salon.", But);
            var battant = Object.FindObjectsByType<Transform>().Single(t => t.name == "PorteEntree").GetComponentInChildren<Renderer>().bounds;
            Assert.IsTrue(battant.min.x > Monde(6, 0, 0).x - 0.02f && battant.max.z < Monde(0, 0, 3.3f).z, "à plat contre le mur : " + battant);
            yield return PrendreAvecTexte("hist-07-porte-ouverte");
            yield return Avance(70);
            Assert.Greater(Place.z, 4, "on n'entre pas");
        }

        // Texte de la bande, ou null si l'objet se suffit.
        string TexteLu => Affichage.Q("bandeTexte").resolvedStyle.display == DisplayStyle.Flex ? Affichage.Q<Label>("bandeTexte").text : null;
        bool Lit => Affichage.Q("bande").resolvedStyle.display == DisplayStyle.Flex;

        // L'objet arrive devant les yeux, entier, bien droit, au-dessus de la bande.
        IEnumerator SeLitDePres()
        {
            var lecture = Object.FindAnyObjectByType<Lecture>();
            yield return Reel(() => lecture.Installee, 3);
            Assert.IsTrue(lecture.Installee);
            yield return Attendre(3);
            var bande = Affichage.Q("bande").worldBound;
            float haut = 1f - bande.yMin / Affichage.worldBound.height;
            var prise = lecture.Tenu.Value;
            for (int i = 0; i < 4; i++)
            {
                Vector3 coin = Camera.main.WorldToViewportPoint(prise.centre + prise.rotation * new Vector3((i % 2 - 0.5f) * prise.taille.x, (i / 2 - 0.5f) * prise.taille.y, 0));
                Assert.IsTrue(coin.z > 0.1f && coin.x > 0.02f && coin.x < 0.98f && coin.y > haut + 0.01f && coin.y < 0.98f, "objet hors de la vue : " + coin + ", bande à " + haut);
            }
            Assert.IsTrue(bande.Contains(Affichage.Q("invite").worldBound.center), "la touche n'est pas dans la bande");
            if (TexteLu != null) Assert.IsFalse(Affichage.Q("bandeTexte").worldBound.Overlaps(Affichage.Q("invite").worldBound), "la touche cache le texte");
        }

        // En s'éloignant, l'objet retourne exactement à sa place.
        IEnumerator SeReposeEnPartant(MotAffiche papier)
        {
            var lecture = Object.FindAnyObjectByType<Lecture>();
            Vector3 pieds = elias.transform.position, place = papier.Modele.localPosition;
            yield return Appuyer(Key.E);
            yield return SeLitDePres();
            elias.Placer(pieds + Vector3.up * 0.01f + (pieds - papier.transform.position).normalized * 3f, 270, false);
            yield return Reel(() => lecture.Tenu == null, 3);
            Assert.IsNull(lecture.Tenu);
            Assert.IsFalse(papier.Ouvert || Lit);
            Assert.Less(Vector3.Distance(papier.Modele.localPosition, place), 0.0001f, "il n'est pas revenu à sa place");
            Assert.AreEqual(1f, papier.Modele.localScale.x, 0.001f);
        }

        PieceTableau Trouver(string nom) => Object.FindObjectsByType<PieceTableau>(FindObjectsInactive.Include).Single(p => p.Nom == nom);

        [UnityTest, Timeout(170000)]
        public IEnumerator Le_Tableau_Se_Complete_Et_Dit_Ou_Aller()
        {
            var tableau = Object.FindAnyObjectByType<TableauEnquete>();
            var moka = Object.FindAnyObjectByType<Moka>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            var porte = Object.FindAnyObjectByType<PorteACle>();
            Object.FindAnyObjectByType<Piratage>().PrendreCle();
            porte.Utiliser();
            racine.Find("Meubles/Porte d'Elias").gameObject.SetActive(false);
            Objet("PorteElias").gameObject.SetActive(false);
            Vector3 devantTableau = Monde(7.4f, 0.05f, 7.1f);
            yield return Fixer(devantTableau, tableau.transform.position);
            Assert.AreEqual("Trouve ce qui est arrivé à ta mère. Allume Moka, la vieille tour du salon.", But);
            Assert.IsNull(Invite, "rien à épingler");
            // Il peut d'abord penser au courrier, puisqu'il vient de prendre la clé.
            yield return Reel(() => Pensee != null && Pensee.StartsWith("Son enquête"), 12);
            Assert.AreEqual("Son enquête. Il manque des pièces.", Pensee);
            yield return PrendreAvecTexte("tab-01-eteint");

            moka.Utiliser();
            yield return Jusqua(() => elias.Installe, 3, "assis");
            moka.Valider();
            yield return Attendre(3);
            moka.Valider();
            yield return Jusqua(() => !moka.Demarre, 2, "Moka prêt");
            moka.Utiliser();
            yield return Jusqua(() => !elias.EstAssis, 3, "debout");
            foreach (var lampes in racine.GetComponentsInChildren<Lampes>()) if (lampes.name != "Lampe du tableau") lampes.Allumer(true, true);
            tableau.Eclairer();
            yield return Fixer(devantTableau, tableau.transform.position);
            yield return Reel(() => Pensee == null, 8);
            yield return Attendre(100);
            StringAssert.Contains("0 sur 4", But);
            yield return PrendreAvecTexte("tab-02-vide");

            // La lettre et la page se lisent, puis se gardent.
            IEnumerator Prendre(string nom, Vector3 pieds, string extrait)
            {
                var piece = Trouver(nom);
                yield return Fixer(pieds, piece.transform.position);
                Assert.AreEqual("E regarder", Invite, nom);
                yield return PrendreAvecTexte("piece-" + nom + "-0");
                yield return Appuyer(Key.E);
                yield return null;
                if (extrait == null) Assert.IsNull(TexteLu, nom);
                else StringAssert.Contains(extrait, TexteLu);
                Assert.AreEqual("E garder", Invite, nom);
                yield return SeLitDePres();
                yield return PrendreAvecTexte("piece-" + nom + "-1");
                yield return Appuyer(Key.E);
                Assert.IsFalse(piece.gameObject.activeInHierarchy, nom);
                yield return null;
                Assert.IsFalse(Lit, nom);
            }
            IEnumerator Epingler(int total, string pensee)
            {
                yield return Fixer(devantTableau, tableau.transform.position);
                Assert.AreEqual("E épingler sur le tableau", Invite);
                yield return Appuyer(Key.E);
                Assert.AreEqual(total, tableau.Epinglees);
                yield return Reel(() => Pensee == pensee, 8);
                Assert.AreEqual(pensee, Pensee);
            }
            yield return Prendre("lettre", Monde(2.62f, 0.05f, 8.1f), null);
            Assert.AreEqual("Épingle ta trouvaille sur le tableau du salon.", But);
            yield return Epingler(1, "Elle posait des questions. L’agence voulait la faire taire.");
            StringAssert.Contains("1 sur 4", But);
            Assert.IsNull(Invite);
            yield return PrendreAvecTexte("tab-03-une");
            yield return Prendre("carnet", Monde(10.62f, 0.05f, 0.95f), "Une clé par zone");

            // Le badge ne se voit qu'une fois l'armoire ouverte.
            var armoire = Object.FindAnyObjectByType<PorteArmoire>();
            yield return Fixer(Monde(11.75f, 0.05f, 5.75f), armoire.transform.position);
            Assert.AreEqual("E ouvrir", Invite);
            Assert.IsNotNull(Pensee);
            Assert.AreEqual(DisplayStyle.Flex, Affichage.Q("annonce").resolvedStyle.display);
            Assert.IsFalse(Affichage.Q("annonce").worldBound.Overlaps(Affichage.Q("pensee").worldBound), "deux textes l'un sur l'autre");
            yield return PrendreAvecTexte("piece-armoire");
            yield return Appuyer(Key.E);
            yield return Jusqua(() => armoire.Ouverte, 3, "armoire ouverte");
            yield return Prendre("badge", Monde(11.75f, 0.05f, 5.75f), "C’est elle qui l’a construit");

            // La cassette s'écoute avant d'être épinglée.
            yield return Prendre("cassette", Monde(3.3f, 0.05f, 4.35f), null);
            Assert.AreEqual("Écoute la cassette d’Hélène sur Moka.", But);
            yield return Epingler(2, "Maman a construit ce réseau. Et maintenant, il ferme tout.");
            yield return Epingler(3, "Quatre clés pour ouvrir le Cœur.");
            Assert.IsNull(Invite, "épinglée sans l'écouter");
            var lecteur = Object.FindAnyObjectByType<LecteurCassette>();
            yield return Fixer(Monde(5.75f, 0.05f, 10.2f), lecteur.transform.position + Vector3.up * 0.05f);
            Assert.AreEqual("E écouter la cassette", Invite);
            yield return PrendreAvecTexte("cassette-0-lecteur");
            yield return Appuyer(Key.E);
            var parole = moka.Lignes.parent.Q<Label>("parole");
            yield return Reel(() => parole.text.Contains("rentrée"), 8);
            StringAssert.Contains("je ne suis pas rentrée", parole.text);
            Assert.AreEqual("Entrée passer", Invite);
            Assert.IsNull(Pensee, "une pensée cache Moka");
            yield return PrendreAvecTexte("cassette-1-helene");
            yield return Reel(() => parole.text.Contains("laissé quelque chose"), 25);
            yield return PrendreAvecTexte("cassette-2-helene");
            yield return Reel(() => !moka.Demarre, 25);
            yield return Attendre(3);
            Assert.AreEqual("Commence par l’agence. Et mange quelque chose.", parole.text);
            Assert.LessOrEqual(parole.layout.yMax, parole.parent.layout.height + 1, "le texte dépasse");
            foreach (string phrase in Object.FindAnyObjectByType<Piratage>().Textes["cassette.helene"].Split('\n'))
                Assert.LessOrEqual(parole.MeasureTextSize(phrase, parole.contentRect.width, VisualElement.MeasureMode.Exactly, 0, VisualElement.MeasureMode.Undefined).y, parole.contentRect.height, phrase);
            Assert.AreEqual("E se lever", Invite);
            yield return Appuyer(Key.E);
            yield return Jusqua(() => !elias.EstAssis, 3, "debout");
            Assert.AreEqual("Épingle ta trouvaille sur le tableau du salon.", But);

            // La dernière pièce lance l'animation. Rien ne bouge pour Elias pendant ce temps.
            yield return Fixer(devantTableau, tableau.transform.position);
            Vector3 place = elias.transform.position;
            var vueElias = Camera.main;
            yield return Appuyer(Key.E);
            Assert.IsTrue(tableau.Joue);
            Assert.IsNull(But);
            StringAssert.Contains("Entrée passer", Affichage.Q<Label>("aide").text);
            int n = 0;
            foreach (string phrase in new[] { "construit ce réseau", "fait taire", "laissé quelque chose", "Elle y est sûrement", "quatre clés", "agence Altéa", "sortir" })
            {
                yield return Reel(() => Pensee != null && Pensee.Contains(phrase), 12);
                StringAssert.Contains(phrase, Pensee);
                yield return PrendreAvecTexte("anim-" + n++);
            }
            yield return Reel(() => tableau.Complet, 12);
            Assert.IsTrue(tableau.Complet);
            Assert.IsFalse(interfaces.Bloquees);
            Assert.IsTrue(vueElias.enabled && !tableau.Vue.enabled);
            Assert.Less(Vector3.Distance(place, elias.transform.position), 0.05f);
            yield return Attendre(3);
            Assert.AreEqual("Retrouve ta mère. Première clé : l’agence Altéa. Branche-toi dans le local technique, en bas.", But);
            Assert.IsNull(Pensee);
            Assert.IsNull(Invite);
            yield return PrendreAvecTexte("tab-04-fini");
            // La porte de l'immeuble est fermée par le réseau : Moka dit où aller.
            yield return Appuyer(Key.H);
            yield return Attendre(3);
            Assert.AreEqual("Le réseau ferme la sortie. Branche-toi dans le local technique, en bas.", Affichage.Q<Label>("voixTexte").text);
            Assert.IsFalse(Affichage.Q("voix").worldBound.Overlaps(Affichage.Q("objectif").worldBound), "bandeau sur l'objectif");
            yield return PrendreAvecTexte("tab-05-indice");
            // En bas : le but change une fois branché, puis une fois relié.
            var piratage = Object.FindAnyObjectByType<Piratage>();
            yield return Apprendre(piratage);
            elias.Placer(new Vector3(16.6f, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            piratage.Brancher();
            yield return Attendre(3);
            Assert.AreEqual("Ouvre la sortie, P-03, puis lance link : ton téléphone pourra l’ouvrir.", But);
            yield return Reel(() => Affichage.Q("voix").resolvedStyle.display == DisplayStyle.None, 10);
            yield return Appuyer(Key.H);
            yield return Attendre(3);
            Assert.AreEqual("Choisis P-03 sur le plan, ouvre-la, puis lance link.", Affichage.Q<Label>("voixTexte").text);
            yield return PrendreAvecTexte("tab-06-link");
            Assert.IsTrue(piratage.Executer("door 3 open", Outil.Ordinateur).Reussie);
            Assert.IsTrue(piratage.Executer("link", Outil.Ordinateur).Reussie);
            piratage.Debrancher();
            yield return Attendre(3);
            Assert.AreEqual("Va à la sortie, puis ouvre P-03 avec ton téléphone.", But);
            yield return Reel(() => Affichage.Q("voix").resolvedStyle.display == DisplayStyle.None, 10);
            yield return Appuyer(Key.H);
            yield return Attendre(3);
            Assert.AreEqual("Près de la sortie, choisis P-03 sur ton téléphone et ouvre-la.", Affichage.Q<Label>("voixTexte").text);
        }

        [UnityTest]
        public IEnumerator L_Animation_Du_Tableau_Se_Passe_Et_S_Arrete_Avec_La_Pause()
        {
            var tableau = Object.FindAnyObjectByType<TableauEnquete>();
            foreach (string nom in new[] { "badge", "lettre", "carnet", "cassette" }) tableau.Prendre(nom);
            tableau.CassetteEcoutee();
            yield return Fixer(Monde(7.4f, 0.05f, 7.1f), tableau.transform.position);
            for (int i = 0; i < 4; i++) yield return Appuyer(Key.E);
            Assert.IsTrue(tableau.Joue);
            yield return Attendre(20);
            yield return Appuyer(Key.Backquote);
            Vector3 place = tableau.Vue.transform.position;
            yield return Appuyer(Key.Enter);
            yield return Attendre(20);
            Assert.AreEqual(place, tableau.Vue.transform.position, "bouge pendant la pause");
            yield return Appuyer(Key.Backquote);
            yield return Appuyer(Key.Enter);
            yield return Jusqua(() => tableau.Complet, 2, "passée");
            Assert.IsTrue(Camera.main != null && !tableau.Vue.enabled);
            Assert.IsNull(Pensee);
        }

        [UnityTest]
        public IEnumerator Les_Traces_D_Helene_Se_Lisent_Et_Elias_Y_Pense_Une_Fois()
        {
            racine.Find("Meubles/Porte d'Elias").gameObject.SetActive(false);
            foreach (var lampes in racine.GetComponentsInChildren<Lampes>()) lampes.Allumer(true, true);
            foreach (var (nom, pieds, extrait) in new[]
            {
                ("travaux", new Vector3(7.4f, 0.05f, 5.75f), null), ("velo", new Vector3(11.9f, 0.05f, 5.75f), null), ("lettres", new Vector3(9.3f, 0.05f, 1.6f), "Classé sans suite"),
                ("cartes", Monde(1.85f, 0.05f, 4.4f), "Quinze cartes"), ("dessin", Monde(2.95f, 0.05f, 4.4f), "Il voit déjà les failles"), ("carnet", Monde(10.75f, 0.05f, 1), "Quatre clés"), ("tampon", Monde(10.05f, 0.05f, 8.5f), null),
            })
            {
                var papier = GameObject.Find("Papier, " + nom).GetComponent<MotAffiche>();
                yield return Fixer(pieds, papier.transform.position);
                Assert.AreEqual("E regarder", Invite, nom);
                yield return PrendreAvecTexte("trace-" + nom + "-0");
                yield return Appuyer(Key.E);
                Assert.IsTrue(papier.Ouvert, nom);
                yield return null;
                if (extrait == null) Assert.IsNull(TexteLu, nom);
                else StringAssert.Contains(extrait, TexteLu);
                yield return SeLitDePres();
                yield return PrendreAvecTexte("trace-" + nom + "-1");
                yield return Appuyer(Key.E);
                Assert.IsFalse(papier.Ouvert, nom);
                if (nom != "velo") continue;
                yield return Reel(() => Pensee != null, 3);
                Assert.AreEqual("Mon vélo. Elle l’a gardé.", Pensee);
                yield return Reel(() => Pensee == null, 10);
                yield return Reel(() => Pensee != null, 1.5f);
                Assert.IsNull(Pensee, "il le pense deux fois");
            }
            foreach (var (nom, pieds, phrase) in new[]
            {
                ("fenetre", Monde(7.1f, 0.05f, 10.5f), "Il y avait plus de lumières, avant."), ("plante", Monde(4.9f, 0.05f, 10.3f), "Elle ne l’aurait jamais oubliée."), ("porte", Monde(8.2f, 0.05f, 9.9f), "Fermée à clé. Elle ne fermait jamais."),
            })
            {
                yield return Fixer(pieds, GameObject.Find("Pensée, " + nom).transform.position);
                yield return Reel(() => Pensee != null, 3);
                Assert.AreEqual(phrase, Pensee);
                yield return PrendreAvecTexte("trace-" + nom);
                yield return Reel(() => Pensee == null, 10);
            }
        }

        [UnityTest]
        public IEnumerator Les_Compteurs_Et_La_Sortie_Gardent_Un_Fichier()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            yield return Apprendre(piratage);
            elias.Placer(new Vector3(16.6f, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            yield return Appuyer(Key.O);
            var ecran = Object.FindAnyObjectByType<Interfaces>().Ouvert;
            piratage.Brancher();
            ecran.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "P-03"), false);
            yield return Attendre(3);
            StringAssert.Contains("regle7.txt", ecran.Racine.Q<Label>("info").text);
            Assert.AreEqual("door 03 open", ecran.Racine.Q<Label>("agirCommande").text);
            Assert.IsTrue(piratage.Executer("read compteurs.txt", Outil.Ordinateur).Reussie);
            StringAssert.Contains("Alerte classée", piratage.Textes[piratage.DocumentOuvert.Texte]);
            Assert.IsTrue(piratage.Executer("read regle7.txt", Outil.Ordinateur).Reussie);
            yield return Attendre(3);
            var texte = ecran.Racine.Q<Label>("documentTexte");
            StringAssert.Contains("Règle 7", texte.text);
            Assert.LessOrEqual(texte.layout.yMax, ecran.Racine.Q("document").layout.height - 5, "le fichier dépasse");
            yield return Reel(() => false, 1);
            Assert.IsNull(Pensee, "il pense par-dessus l'ordinateur");
            yield return Appuyer(Key.O);
            yield return Reel(() => Pensee != null, 3);
            Assert.AreEqual("La règle 7. J’avais 17 ans, et cette porte était déjà fermée.", Pensee);
        }

        [UnityTest]
        public IEnumerator On_Lit_Le_Mot_De_L_Ascenseur_Et_On_Le_Repose()
        {
            var mot = GameObject.Find("Mot de l'ascenseur").GetComponent<MotAffiche>();
            elias.Placer(new Vector3(7.4f, 0.05f, 6.29f), 90, false);
            yield return Attendre(5);
            Assert.AreEqual("E regarder", Invite);
            Assert.IsFalse(Lit);
            yield return PrendreAvecTexte("mot-0-mur");
            yield return Appuyer(Key.E);
            yield return SeLitDePres();
            Assert.AreEqual("Elle s’appelle l’escalier.", TexteLu);
            Assert.AreEqual("E reposer", Invite);
            yield return PrendreAvecTexte("mot-1-lu");
            yield return Appuyer(Key.E);
            yield return Reel(() => Object.FindAnyObjectByType<Lecture>().Tenu == null, 3);
            Assert.IsFalse(Lit);
            yield return SeReposeEnPartant(mot);
        }

        // Les lettres ont déjà disparu une fois : chaque lettre du jeu est dans la police, et on les voit à l'écran, même après un nouveau chargement.
        [UnityTest]
        public IEnumerator Les_Lettres_Se_Voient()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var police = Affichage.Q<Label>("objectifTexte").resolvedStyle.unityFontDefinition.fontAsset;
            Assert.IsNotNull(police);
            Assert.AreEqual(UnityEngine.TextCore.Text.AtlasPopulationMode.Static, police.atlasPopulationMode, "la police peut encore changer pendant le jeu");
            var connues = new HashSet<uint>(police.characterTable.Select(c => c.unicode));
            var fichier = (TextAsset)typeof(Piratage).GetFields(System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).First(c => c.FieldType == typeof(TextAsset)).GetValue(piratage);
            string absentes = new(fichier.text.Where(c => c >= ' ' && !connues.Contains(c)).Distinct().ToArray());
            Assert.AreEqual("", absentes);
            for (int tour = 0; tour < 2; tour++)
            {
                if (tour > 0)
                {
                    yield return SceneManager.LoadSceneAsync(SceneManager.GetActiveScene().buildIndex);
                    yield return Attendre(5);
                }
                yield return Reel(() => But != null, 3);
                var zone = Affichage.Q("objectifTexte").worldBound;
                var panneau = GameObject.Find("Affichage de la pause").GetComponent<UIDocument>().panelSettings;
                var image = new RenderTexture(1600, 900, 24);
                panneau.targetTexture = image;
                panneau.clearColor = true;
                yield return Attendre(4);
                RenderTexture.active = image;
                var texture = new Texture2D(1600, 900, TextureFormat.RGBA32, false);
                texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
                RenderTexture.active = null;
                panneau.targetTexture = null;
                panneau.clearColor = false;
                int clairs = texture.GetPixels((int)zone.xMin, 900 - (int)zone.yMax, (int)zone.width, (int)zone.height).Count(c => c.grayscale > 0.6f);
                Assert.Greater(clairs, But.Length * 15, "lettres invisibles, tour " + tour);
            }
        }

        [UnityTest]
        public IEnumerator Passer_La_Porte_De_Sortie_Charge_L_Agence()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var sortie = Object.FindAnyObjectByType<SortieDuNiveau>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            yield return Apprendre(piratage);
            elias.Placer(new Vector3(16.6f, 0.05f, 3.6f), 270, false);
            yield return Attendre(3);
            piratage.Brancher();
            Assert.IsTrue(piratage.Executer("door 3 open", Outil.Ordinateur).Reussie);
            Assert.IsTrue(piratage.Executer("link", Outil.Ordinateur).Reussie);
            piratage.Debrancher();
            elias.Placer(new Vector3(0.9f, 0.05f, 3.6f), 270, false);
            yield return Attendre(240);
            Assert.IsFalse(sortie.Finie);
            Assert.IsTrue(piratage.Executer("door 3 open", Outil.Telephone).Reussie);
            // Enquête pas finie : porte ouverte ou non, il reste, et il dit pourquoi, à chaque fois.
            for (int essai = 0; essai < 2; essai++)
            {
                if (essai > 0) Assert.IsTrue(piratage.Executer("door 3 open", Outil.Telephone).Reussie);
                // Au départ, il peut d'abord finir sa première pensée.
                yield return Reel(() => Pensee == "Je n’ai pas fini là-haut.", 14);
                Assert.AreEqual("Je n’ai pas fini là-haut.", Pensee);
                InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
                yield return Attendre(100);
                InputSystem.QueueStateEvent(clavier, new KeyboardState());
                Assert.Greater(elias.transform.position.x, 0.2f, "il sort trop tôt");
                Assert.IsFalse(interfaces.Bloquees);
                yield return PrendreAvecTexte("sortie-0-refus");
                yield return Reel(() => Pensee == null, 10);
                yield return Attendre(240);
            }
            typeof(TableauEnquete).GetProperty("Complet").SetValue(Object.FindAnyObjectByType<TableauEnquete>(), true);
            Object.FindAnyObjectByType<Piratage>().PrendreCle();
            Object.FindAnyObjectByType<PorteACle>().Utiliser();
            yield return Attendre(3);
            Assert.AreEqual("Va à la sortie, puis ouvre P-03 avec ton téléphone.", But);
            elias.Placer(new Vector3(0.9f, 0.05f, 3.6f), 270, false);
            Assert.IsTrue(piratage.Executer("door 3 open", Outil.Telephone).Reussie);
            yield return Attendre(50);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Jusqua(() => interfaces.Bloquees, 3, "un pas dehors");
            // Le passage au noir dure en secondes réelles.
            for (float fin = Time.realtimeSinceStartup + 5; !sortie.Finie && Time.realtimeSinceStartup < fin;) yield return null;
            Assert.IsTrue(sortie.Finie, "écran noir");
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.Greater(elias.transform.position.x, -2.9f, "arrêté avant le bord");
            Assert.AreEqual(0, elias.transform.position.y, 0.06f);
            var voile = Affichage.Q("voile");
            Assert.AreEqual(1, voile.resolvedStyle.opacity, 0.01f);
            Assert.AreEqual("Agence Altéa", voile.Q<Label>("echecTitre").text);
            for (float fin = Time.realtimeSinceStartup + 5; !voile.Q<Label>("chargementTexte").text.Contains("5") && Time.realtimeSinceStartup < fin;) yield return null;
            yield return PrendreAvecTexte("sortie-1-chargement");
            for (float fin = Time.realtimeSinceStartup + 30; sortie != null && Time.realtimeSinceStartup < fin;) yield return null;
            Assert.AreEqual("Agence", SceneManager.GetActiveScene().name);
            var arrivee = Object.FindAnyObjectByType<ArriveeNiveau>();
            for (float fin = Time.realtimeSinceStartup + 15; !arrivee.Finie && Time.realtimeSinceStartup < fin;) yield return null;
            Assert.IsTrue(arrivee.Finie, "l'écran s'efface");
            Assert.AreEqual(DisplayStyle.None, Affichage.Q("voile").resolvedStyle.display);
            var ici = Object.FindAnyObjectByType<Piratage>();
            Assert.IsTrue(ici.ATelephone && ici.AOrdinateur, "il a gardé ses outils");
        }

        [UnityTest]
        public IEnumerator Apres_L_Agence_Il_Donne_La_Cle_Et_La_Galerie_S_Eteint()
        {
            Assert.IsFalse(Object.FindAnyObjectByType<RetourAppartement>().EnCours, "pas au premier passage");
            RetourAppartement.Demande = true;
            yield return SceneManager.LoadSceneAsync("Appartement");
            racine = GameObject.Find("Appartement").transform;
            elias = Object.FindAnyObjectByType<DeplacementElias>();
            corps = elias.GetComponent<CharacterController>();
            var retour = Object.FindAnyObjectByType<RetourAppartement>();
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            var voix = Object.FindAnyObjectByType<VoixMoka>();
            var tableau = Object.FindAnyObjectByType<TableauEnquete>();
            string T(string cle) => piratage.Textes[cle];
            Assert.IsTrue(retour.EnCours);
            Assert.IsFalse(RetourAppartement.Demande, "une seule fois");

            // L'appartement est comme il l'a laissé.
            yield return Reel(() => But == T("retour.but"), 15);
            Assert.AreEqual(T("retour.but"), But);
            Assert.IsTrue(piratage.ATelephone && piratage.AOrdinateur && Object.FindAnyObjectByType<Moka>().Allume && tableau.Complet);
            Assert.IsTrue(Appareil("P-02").GetComponent<PorteCode>().Ouverte, "sa chambre est ouverte");
            Assert.IsNull(Object.FindAnyObjectByType<TelephonePose>(), "le téléphone n'est plus sur le meuble");
            Assert.IsNull(Object.FindAnyObjectByType<OrdinateurPose>(), "l'ordinateur n'est plus dans l'atelier");
            Assert.IsFalse(piratage.Connait("cam"));
            Assert.IsFalse(retour.GalerieEteinte);
            yield return Attendre(20);
            Assert.IsNull(Pensee);
            yield return PrendreAvecTexte("retour-1-arrivee");

            // Il marche de l'entrée jusqu'à Moka, puis branche le câble.
            Vector3 debut = Place;
            elias.Placer(elias.transform.position, 0, false);
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Attendre(60);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            Assert.Greater(Place.z, debut.z + 1.5f, "rien ne barre l'entrée");
            yield return Fixer(Monde(6.4f, 0.05f, 9.9f), Monde(6.2f, 1.1f, 11.4f));
            Assert.IsNull(Invite, "rien d'autre à faire que brancher");
            yield return PrendreAvecTexte("retour-2-moka");
            yield return Appuyer(Key.O);
            Assert.IsNotNull(interfaces.Ouvert, "l'ordinateur est ouvert");
            yield return Reel(() => !interfaces.EnMouvement, 3);
            piratage.Brancher();
            Assert.AreEqual(Reseau.APP, piratage.PriseBranchee.Reseau);
            yield return Reel(() => voix.Phrase == T("retour.cle"), 3);
            Assert.AreEqual(T("retour.cle"), voix.Phrase);
            yield return PrendreAvecTexte("retour-3-cle");
            yield return Reel(() => voix.Phrase == T("retour.cam"), 15);
            Assert.AreEqual(T("retour.cam"), voix.Phrase);
            Assert.IsTrue(piratage.Connait("cam"));
            yield return PrendreAvecTexte("retour-4-cam");
            yield return Reel(() => But == T("retour.ranger"), 15);
            Assert.AreEqual(T("retour.ranger"), But);
            yield return Attendre(60);
            Assert.IsFalse(retour.GalerieEteinte, "il doit pouvoir la voir s'éteindre");
            yield return Appuyer(Key.Escape);
            Assert.IsNull(interfaces.Ouvert);

            // La galerie s'éteint devant lui.
            yield return Fixer(Monde(6.5f, 0.05f, 10.2f), Monde(6.5f, 1.7f, 12));
            yield return PrendreAvecTexte("retour-5-allumee");
            yield return Jusqua(() => retour.GalerieEteinte, 8, "la galerie s'éteint");
            yield return PrendreAvecTexte("retour-6-eteinte");
            yield return Reel(() => voix.Phrase == T("retour.galerie"), 5);
            Assert.AreEqual(T("retour.galerie"), voix.Phrase);
            yield return Reel(() => Pensee == T("retour.pensee"), 15);
            Assert.AreEqual(T("retour.pensee"), Pensee);
            yield return PrendreAvecTexte("retour-7-pensee");

            // Le tableau, puis « À suivre ».
            yield return Reel(() => But == T("retour.epingler"), 15);
            Assert.AreEqual(T("retour.epingler"), But);
            yield return Fixer(Monde(7.4f, 0.05f, 7.1f), Monde(8.8f, 1.4f, 7.1f));
            Assert.IsNotNull(Invite, "il peut épingler");
            yield return PrendreAvecTexte("retour-8-tableau");
            yield return Appuyer(Key.E);
            Assert.IsTrue(tableau.Joue);
            yield return Attendre(150);
            yield return PrendreAvecTexte("retour-9-epinglee");
            yield return Reel(() => retour.Finie, 40);
            Assert.IsTrue(retour.Finie);
            Assert.AreEqual(T("retour.suivre"), Affichage.Q<Label>("echecTitre").text);
            yield return PrendreAvecTexte("retour-10-suivre");
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.Enter));
            yield return Reel(() => retour == null, 30);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return Attendre(5);
            Assert.IsFalse(Object.FindAnyObjectByType<RetourAppartement>().EnCours, "la partie recommence du début");
        }

        [UnityTest]
        public IEnumerator Images_Des_Deux_Etages()
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) Assert.Ignore("seulement pendant les contrôles");
            var vue = Camera.main;
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            IEnumerator Prendre(string nom)
            {
                yield return Attendre(45);
                var image = new RenderTexture(1600, 900, 24);
                vue.targetTexture = image;
                vue.Render();
                RenderTexture.active = image;
                var texture = new Texture2D(1600, 900);
                texture.ReadPixels(new Rect(0, 0, 1600, 900), 0, 0);
                File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
                RenderTexture.active = null;
                vue.targetTexture = null;
            }
            yield return Apprendre(piratage);
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return Appuyer(Key.T);
            piratage.Executer("scan", Outil.Telephone);
            yield return Prendre("etage-1-haut");
            interfaces.Ouvert.Plan.Choisir(Appareil("FOU-01"), false);
            yield return Prendre("etage-2-four");
            interfaces.Ouvert.Plan.Choisir(null, false);
            interfaces.Ouvert.Plan.Voir(piratage.Plans.Single(p => p.hauteur < 1));
            yield return Prendre("etage-3-bas-vu-du-haut");
            yield return Appuyer(Key.T);
            elias.Placer(new Vector3(16.6f, 0.05f, 3.6f), 270, false);
            yield return Appuyer(Key.O);
            piratage.Brancher();
            piratage.Executer("door 3 open", Outil.Ordinateur);
            interfaces.Ouvert.Plan.Choisir(Appareil("CPT-01"), true);
            yield return Prendre("etage-4-ordi");
            piratage.Executer("link", Outil.Ordinateur);
            yield return Appuyer(Key.O);
            piratage.Debrancher();
            elias.Placer(new Vector3(3.2f, 0.05f, 3.6f), 270, false);
            yield return Appuyer(Key.T);
            piratage.Executer("scan", Outil.Telephone);
            piratage.Executer("door 3 open", Outil.Telephone);
            interfaces.Ouvert.Plan.Choisir(Appareil("P-03"), false);
            yield return Prendre("etage-5-sortie");
        }

        // Éteinte, l'émission avance quand même. Les trois morceaux s'enchaînent, puis recommencent.
        [UnityTest]
        public IEnumerator La_Radio_Commence_Au_Premier_Allumage_Puis_Melange_Les_Morceaux()
        {
            var radio = Object.FindAnyObjectByType<Radio>();
            object Champ(string nom) => typeof(Radio).GetField(nom, System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).GetValue(radio);
            var clips = (AudioClip[])Champ("morceaux");
            float fondu = (float)Champ("fondu");
            var sources = radio.GetComponents<AudioSource>();
            Assert.AreEqual(3, clips.Length);
            Assert.AreEqual(2, sources.Length);
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return Attendre(60);
            Assert.AreEqual(-1, radio.Morceau, "rien ne tourne avant le premier allumage");
            Assert.AreEqual(0, radio.Position);

            radio.Basculer();
            yield return Attendre(3);
            Assert.Less(radio.Position, 1, "le premier morceau part du début");
            Assert.IsTrue(sources.Any(s => s.isPlaying));
            radio.Basculer();
            double avant = radio.Position;
            float debut = Time.unscaledTime;
            yield return Attendre(60);
            Assert.AreEqual(Time.unscaledTime - debut, radio.Position - avant, 0.1, "ensuite elle avance éteinte");
            Assert.IsFalse(sources.Any(s => s.isPlaying));
            yield return Appuyer(Key.Backquote);
            yield return null;
            avant = radio.Position;
            yield return Attendre(30);
            Assert.AreEqual(avant, radio.Position, "la pause l'arrête");
            yield return Appuyer(Key.Backquote);
            radio.Basculer();

            // Neuf passages : trois tours complets, sans jamais répéter.
            var poste = typeof(Radio).GetProperty("Position");
            var ordre = new List<int> { radio.Morceau };
            for (int k = 0; k < 8; k++)
            {
                int ancien = radio.Morceau;
                poste.SetValue(radio, (double)clips[ancien].length - fondu + 0.01);
                yield return Attendre(2);
                Assert.AreEqual(ancien, radio.Precedent, "l'ancien finit pendant le fondu");
                Assert.AreNotEqual(ancien, radio.Morceau, "deux fois de suite");
                poste.SetValue(radio, fondu / 2.0);
                yield return Attendre(3);
                Assert.IsTrue(sources.All(s => s.isPlaying && s.volume > 0.01f), "les deux se croisent");
                Assert.IsTrue(sources.Any(s => s.clip == clips[ancien]) && sources.Any(s => s.clip == clips[radio.Morceau]));
                poste.SetValue(radio, fondu + 0.01);
                yield return Attendre(3);
                Assert.AreEqual(-1, radio.Precedent);
                Assert.AreEqual(1, sources.Count(s => s.isPlaying), "l'ancien s'est tu");
                ordre.Add(radio.Morceau);
            }
            for (int k = 0; k < 9; k += 3) CollectionAssert.AreEquivalent(new[] { 0, 1, 2 }, ordre.Skip(k).Take(3), "chacun son tour : " + string.Join(" ", ordre));
        }

        [UnityTest]
        public IEnumerator Chaque_Son_S_Entend_Dans_Ses_Pieces()
        {
            var moka = Object.FindAnyObjectByType<Moka>().GetComponent<Ecoute>();
            var radio = Object.FindAnyObjectByType<Radio>().GetComponent<Ecoute>();
            var hotte = Appareil("HOT-01").GetComponent<Ecoute>();
            Object.FindAnyObjectByType<Radio>().Basculer();
            foreach (var (nom, place, appartement, musique) in new[]
            {
                ("hall", new Vector3(1.1f, 0.05f, 3.6f), false, false), ("sous le salon", new Vector3(8.5f, 0.05f, 3.6f), false, false), ("palier", Monde(5.5f, 0.05f, 2.2f), false, false),
                ("entrée", Monde(5.5f, 0.05f, 4), true, false), ("entrée, au bord du salon", Monde(6.5f, 0.05f, 5.2f), true, false), ("salle de bain", Monde(11, 0.05f, 4.4f), true, false),
                ("salon", Monde(6.6f, 0.05f, 7), true, true), ("cuisine", Monde(2.2f, 0.05f, 10.6f), true, true), ("chambre d'Elias", Monde(2.5f, 0.05f, 5.5f), true, true),
            })
            {
                elias.Placer(place, 0, false);
                yield return Reel(() => false, 0.8f);
                Assert.AreEqual(appartement ? 1 : 0, moka.Niveau, "Moka, " + nom);
                Assert.AreEqual(appartement ? 1 : 0, hotte.Niveau, "hotte, " + nom);
                Assert.AreEqual(musique ? 1 : 0, radio.Niveau, "radio, " + nom);
                Assert.AreEqual(musique, radio.GetComponents<AudioSource>().Any(s => s.isPlaying && s.volume > 0.01f), "musique, " + nom);
            }
        }

        [UnityTest]
        public IEnumerator Une_Commande_Lancee_Finit_Meme_Si_On_Range_Le_Telephone()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            var lampe = Groupe("Lampe du salon");
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return Appuyer(Key.T);
            var ecran = interfaces.Ouvert;
            string[] Proposees() => ecran.Racine.Q("suggestions").Query<Label>().ToList().Select(l => l.text).ToArray();
            piratage.Executer("scan", Outil.Telephone);
            yield return Attendre(3);
            CollectionAssert.AreEqual(new[] { "scan" }, Proposees(), "sans cible, rien que scan");
            ecran.Plan.Choisir(Appareil("LAM-01"), false);
            yield return Attendre(3);
            CollectionAssert.AreEqual(new[] { "light salon on" }, Proposees().Take(1));
            Assert.IsTrue(Proposees().Skip(1).All(c => c == "info LAM-01"), string.Join(", ", Proposees()));

            ecran.Proposer("light salon on");
            yield return Appuyer(Key.T);
            Assert.IsNull(interfaces.Ouvert);
            Assert.AreEqual(0, lampe.Puissance, "pas encore finie");
            yield return Reel(() => lampe.Puissance > 0, 3);
            Assert.AreEqual(1, lampe.Puissance, "allumée d'un coup");
            yield return null;
            Assert.AreEqual("zone salon allumée", Affichage.Q<Label>("annonce").text);
            Assert.AreEqual(DisplayStyle.Flex, Affichage.Q("annonce").resolvedStyle.display);
            piratage.Executer("light salon off", Outil.Telephone);
            Assert.AreEqual(0, lampe.Puissance, "éteinte d'un coup");

            // Un clic à côté enlève la cible.
            yield return Appuyer(Key.T);
            ecran.Plan.Choisir(Appareil("LAM-01"), false);
            typeof(VuePlan).GetMethod("Toucher", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).Invoke(ecran.Plan, new object[] { new Vector2(-500, -500) });
            Assert.IsNull(ecran.Plan.Selection);
        }

        [UnityTest]
        public IEnumerator Images_Des_Ecrans_Sans_Frappe()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            yield return Apprendre(piratage);
            foreach (var lampes in racine.GetComponentsInChildren<Lampes>()) lampes.Allumer(true, true);
            elias.Placer(new Vector3(13.6f, 0.05f, 3.6f), 90, false);
            yield return Baisser(38);
            yield return PrendreAvecTexte("sol-1");
            elias.Placer(new Vector3(14.6f, 0.05f, 2.6f), 45, false);
            yield return Baisser(55);
            yield return PrendreAvecTexte("sol-2");
            yield return Fixer(Monde(3.15f, 0.05f, 9.85f), Monde(2.62f, 0.8f, 9.28f));
            yield return PrendreAvecTexte("pommes");
            yield return Fixer(Monde(7.75f, 0.05f, 6.9f), Monde(5.5f, 0.35f, 8.5f));
            yield return PrendreAvecTexte("salon-canape");
            yield return Fixer(Monde(7.1f, 0.05f, 9.3f), Monde(5.3f, 1.05f, 11.8f));
            yield return PrendreAvecTexte("salon-plante");
            yield return Fixer(Monde(7.2f, 0.05f, 8.3f), Monde(8.05f, 0, 10));
            yield return PrendreAvecTexte("cable-salon");
            GameObject.Find("FondPenderie")?.SetActive(false);
            yield return Fixer(Monde(8.5f, 0.05f, 1.2f), Monde(8.6f, 0, 2.7f));
            yield return PrendreAvecTexte("cable-atelier");
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return Baisser(0);
            yield return Appuyer(Key.T);
            piratage.Executer("scan", Outil.Telephone);
            var ecran = Object.FindAnyObjectByType<Interfaces>().Ouvert;
            Assert.IsNull(ecran.Racine.Q<TextField>(), "plus rien à taper");
            ecran.Plan.Choisir(Appareil("RAD-01"), false);
            yield return Attendre(60);
            Assert.AreEqual("ring RAD-01", ecran.Racine.Q("suggestions").Q<Label>().text, "l'appareil choisi d'abord");
            CollectionAssert.AreEqual(new[] { "ring RAD-01", "info RAD-01" }, ecran.Racine.Q("suggestions").Query<Label>().ToList().Select(l => l.text));
            yield return PrendreAvecTexte("ecran-tel");
            yield return Appuyer(Key.T);
            elias.Placer(Monde(8.5f, 0.05f, 10.8f), 0, false);
            yield return Attendre(30);
            yield return Appuyer(Key.O);
            piratage.Brancher();
            ecran = Object.FindAnyObjectByType<Interfaces>().Ouvert;
            Assert.IsNull(ecran.Racine.Q<TextField>(), "plus rien à taper");
            ecran.Plan.Choisir(Appareil("MOK-01"), false);
            yield return Attendre(90);
            yield return PrendreAvecTexte("ecran-ordi");
        }

        // ---------- Pièce secrète ----------

        [UnityTest]
        public IEnumerator Le_Signal_Tombe_A_Zero_Devant_La_Penderie()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            IEnumerator Aller(float x, float z) { elias.Placer(Monde(x, 0.05f, z), 180, false); yield return null; yield return null; }

            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            yield return Aller(6.6f, 9);
            Assert.AreEqual(1, piratage.Signal);
            piratage.Executer("scan", Outil.Telephone);
            var lampe = piratage.Appareils.Single(a => a.Id == "LAM-01");
            Assert.IsTrue(piratage.AccesA(lampe, Outil.Telephone).Utilisable);
            float avant = 1;
            foreach (var (x, z) in new[] { (6.6f, 6.4f), (6.8f, 5.6f), (7.2f, 5), (7.8f, 4.6f) })
            {
                yield return Aller(x, z);
                Assert.Less(piratage.Signal, avant, $"en {x} ; {z}");
                Assert.IsFalse(piratage.SansSignal);
                avant = piratage.Signal;
            }
            yield return Aller(8, 4.1f);
            Assert.IsTrue(piratage.SansSignal);
            Assert.AreEqual("aucun signal", piratage.AccesA(lampe, Outil.Telephone).Etat);
            Assert.AreEqual("aucun signal", piratage.Executer("scan", Outil.Telephone).Texte);
            yield return Aller(6.6f, 8);
            yield return Aller(8, 4.1f);
            Assert.IsTrue(piratage.SansSignal);
            // Seule la penderie trahit l'endroit : ni le palier ni la salle de bain.
            foreach (var (x, z) in new[] { (6.8f, 2.4f), (6, 1), (9.5f, 3.6f), (5.5f, 4), (4.8f, 4) })
            {
                yield return Aller(x, z);
                Assert.IsFalse(piratage.SansSignal, $"signal perdu en {x} ; {z}");
            }
        }

        [UnityTest]
        public IEnumerator On_Pousse_Le_Fond_On_Prend_L_Ordinateur_Et_On_Le_Branche()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            var fond = Object.FindAnyObjectByType<FondSecret>();

            elias.Placer(Monde(8.1f, 0.05f, 4), 180, false);
            yield return Attendre(4);
            Assert.IsNull(Invite, "il faut d'abord le téléphone");
            yield return Reel(() => Pensee != null, 3);
            Assert.AreEqual("Les manteaux de maman. Je ne vais pas fouiller sans raison.", Pensee);
            yield return PrendreAvecTexte("penderie-pensee");
            yield return Reel(() => Pensee == null, 10);
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            elias.Placer(Monde(8.1f, 0.05f, 4.95f), 180, false);
            yield return Attendre(4);
            Assert.IsNull(Invite, "rien d'affiché avant d'être tout près");
            // Fermé, on ne passe pas.
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Attendre(90);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return Attendre(3);
            Assert.Greater(Place.z, 3.8f, "traverse les vêtements");
            Assert.AreEqual("E écarter les vêtements", Invite);
            // Le fond, sous les vêtements, ne répond plus.
            elias.Placer(Monde(8.1f, 0.05f, 4.3f), 180, false);
            yield return Baisser(60);
            yield return Attendre(3);
            Assert.IsNull(Invite, "le fond répond encore");
            // Sur un côté des vêtements aussi, mais pas en tournant le dos.
            elias.Placer(Monde(7.75f, 0.05f, 4), 180, false);
            yield return Attendre(3);
            Assert.AreEqual("E écarter les vêtements", Invite);
            elias.Placer(Monde(8.1f, 0.05f, 4), 0, false);
            yield return Attendre(3);
            Assert.IsNull(Invite);
            elias.Placer(Monde(8.1f, 0.05f, 4), 180, false);
            yield return Attendre(3);
            yield return Appuyer(Key.E);
            yield return Jusqua(() => fond.Ouvert, 3, "fond ouvert");
            yield return null;
            Assert.IsNull(Invite);
            // Ouvert, il est entièrement caché dans le mur, et on passe.
            var planche = racine.InverseTransformPoint(Objet("FondPenderie").GetComponentInChildren<Renderer>().bounds.min);
            Assert.GreaterOrEqual(planche.x, 8.595f);
            // Les vêtements laissent un vrai passage au milieu.
            for (int i = 1; i <= 8; i++)
            {
                var place = Objet("Vetement" + i).GetComponentInChildren<Renderer>().bounds;
                float a = racine.InverseTransformPoint(place.min).x, b = racine.InverseTransformPoint(place.max).x;
                Assert.IsTrue(b < 7.82f || a > 8.38f, $"vêtement {i} au milieu : {a:F2} à {b:F2}");
                Assert.IsTrue(a > 7.4f && b < 8.8f, $"vêtement {i} hors du dressing : {a:F2} à {b:F2}");
            }
            InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
            yield return Attendre(95);
            InputSystem.QueueStateEvent(clavier, new KeyboardState());
            yield return Attendre(3);
            Assert.Less(Place.z, 1.5f, "bloqué dans la penderie");
            Assert.IsTrue(piratage.SansSignal && piratage.EntoureDeBeton);
            Assert.AreEqual("aucun appareil détecté", piratage.Executer("scan", Outil.Telephone).Texte);
            Assert.IsTrue(piratage.Plan.zoneAbsente.Contains(piratage.Plan.VersPlan(elias.transform.position)), "Elias dessiné hors de l'appartement");

            // L'ordinateur.
            yield return Appuyer(Key.O);
            Assert.IsNull(interfaces.Ouvert);
            elias.Placer(Monde(10.05f, 0.05f, 1.1f), 0, false);
            yield return Baisser(45);
            yield return Attendre(3);
            Assert.AreEqual("E prendre l’ordinateur", Invite);
            yield return Appuyer(Key.E);
            Assert.IsTrue(piratage.AOrdinateur);
            StringAssert.Contains("ordinateur", Affichage.Q<Label>("aide").text);
            yield return Appuyer(Key.O);
            var ecran = interfaces.Ouvert;
            Assert.IsNotNull(ecran);
            yield return Attendre(5);
            Assert.IsNull(piratage.PriseProche());
            Assert.AreEqual("rien : branche le câble", piratage.Executer("scan", Outil.Ordinateur).Texte);
            string Lu() => string.Join("|", ecran.Racine.Query<Label>().ToList().Where(l => l.resolvedStyle.display != DisplayStyle.None).Select(l => l.text));
            StringAssert.DoesNotContain("telier", Lu());
            yield return Appuyer(Key.O);

            // La prise du salon.
            elias.Placer(Monde(8.5f, 0.05f, 10.8f), 0, false);
            yield return Appuyer(Key.O);
            Assert.IsNotNull(piratage.PriseProche());
            piratage.Brancher();
            Assert.AreEqual("branché", piratage.Journal.Last().Texte);
            Assert.IsFalse(piratage.PeutRelier, "link n'est pas encore appris");
            CollectionAssert.AreEqual(new[] { "MOK-01", "P-02" }, piratage.Appareils.Where(a => piratage.AccesA(a, Outil.Ordinateur).Utilisable).Select(a => a.Id).ToArray());
            Assert.AreEqual("2 appareils trouvés", piratage.Executer("scan", Outil.Ordinateur).Texte);
            ecran.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "P-02"), false);
            yield return Attendre(3);
            Assert.AreEqual("Voir les liens", ecran.Racine.Q<Label>("agirTexte").text);
            foreach (string interdit in new[] { "telier", "link", "read", "login", "door", "iaisons" })
                StringAssert.DoesNotContain(interdit, Lu());
            yield return Appuyer(Key.O);
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return Attendre(3);
            Assert.IsNull(piratage.PriseBranchee, "trop loin, le câble se débranche");
        }

        // ---------- Chambre d'Elias ----------

        [UnityTest]
        public IEnumerator Le_Message_Puis_La_Photo_Ouvrent_La_Chambre_D_Elias()
        {
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            var porte = Appareil("P-02").GetComponent<PorteBattante>();
            var photo = Object.FindAnyObjectByType<NoteCode>();
            var annonces = new List<string>();
            piratage.Annonce += annonces.Add;
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            Object.FindAnyObjectByType<OrdinateurPose>(FindObjectsInactive.Include).Utiliser();
            void Dire(string commande, bool reussie, string texte)
            {
                var r = piratage.Executer(commande, Outil.Ordinateur);
                Assert.AreEqual(texte, r.Texte);
                Assert.AreEqual(reussie, r.Reussie, commande);
            }
            IEnumerator Marcher(Vector2 de, float angle, int images)
            {
                elias.Placer(Monde(de.x, 0.05f, de.y), angle, false);
                InputSystem.QueueStateEvent(clavier, new KeyboardState(Key.W));
                yield return Attendre(images);
                InputSystem.QueueStateEvent(clavier, new KeyboardState());
                yield return Attendre(3);
            }
            IEnumerator RegarderLaPhoto()
            {
                elias.Placer(Monde(2.2f, 0.05f, 8.2f), 0, false);
                yield return Baisser(48);
                yield return Attendre(5);
            }

            // Fermée, on n'entre pas. Et la photo ne dit rien tant qu'on n'a pas lu le message.
            yield return Marcher(new Vector2(5, 6.5f), 270, 60);
            Assert.Greater(Place.x, 4.2f, "traverse la porte fermée");
            yield return RegarderLaPhoto();
            Assert.IsFalse(photo.Lue);

            // Chaque commande s'apprend au moment où elle sert.
            elias.Placer(Monde(8.5f, 0.05f, 10.8f), 0, false);
            yield return Appuyer(Key.O);
            var ecran = interfaces.Ouvert;
            string Bouton() => ecran.Racine.Q<Label>("agirCommande").text;
            var document = ecran.Racine.Q("document");
            Assert.IsFalse(piratage.Connait("info"));
            annonces.Clear();
            piratage.Brancher();
            Dire("read elias.txt", false, "read : pas encore disponible");
            ecran.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "P-02"), false);
            yield return Attendre(3);
            Assert.AreEqual("info P-02", Bouton());
            Dire("info p-02", true, "relié à : MOK-01, qui garde un message");
            Dire("login p-02 1406", false, "login : pas encore disponible");
            ecran.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "MOK-01"), false);
            yield return Attendre(3);
            Assert.AreEqual("read elias.txt", Bouton());
            Assert.AreEqual(DisplayStyle.None, document.resolvedStyle.display);
            Dire("read cle.txt", false, "fichier introuvable : cle.txt");
            Dire("read elias.txt", true, "elias.txt ouvert");
            yield return Attendre(3);
            Assert.AreEqual(DisplayStyle.Flex, document.resolvedStyle.display);
            var texte = ecran.Racine.Q<Label>("documentTexte");
            StringAssert.Contains("photo dans la cuisine", texte.text);
            Assert.LessOrEqual(texte.layout.yMax, document.layout.height - 5, "le message dépasse de son cadre");
            Dire("door 02 open", false, "door : pas encore disponible");
            ecran.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "P-02"), false);
            yield return Attendre(3);
            Assert.AreEqual("info P-02", Bouton());
            Dire("login p-02 0000", false, "code refusé, encore 2 essais");
            yield return Attendre(3);
            Assert.AreEqual(DisplayStyle.None, document.resolvedStyle.display, "le message se ferme avec la commande suivante");
            yield return Appuyer(Key.O);

            // La photo donne le code.
            yield return RegarderLaPhoto();
            Assert.IsTrue(photo.Lue);
            Assert.AreEqual("photo de la cuisine", piratage.Journal.Last().Commande);
            CollectionAssert.AreEqual(new[] { "Nouvelle commande : info", "Nouvelle commande : read", "Nouvelle commande : login", "Code noté : 1406" }, annonces);

            elias.Placer(Monde(8.5f, 0.05f, 10.8f), 0, false);
            yield return Appuyer(Key.O);
            Dire("login p-02 1406", false, "P-02 : inaccessible, branche le câble");
            piratage.Brancher();
            ecran.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "P-02"), false);
            yield return Attendre(3);
            Assert.AreEqual("login P-02 1406", Bouton());
            var cadenas = porte.GetComponentsInChildren<Renderer>().Where(r => r.name.StartsWith("Cadenas")).ToDictionary(r => r.name, r => r);
            Assert.IsTrue(cadenas["CadenasFerme"].enabled && !cadenas["CadenasOuvert"].enabled);
            Dire("login p-02 1406", true, "code accepté, tu peux ouvrir");
            yield return Attendre(3);
            Assert.IsTrue(!cadenas["CadenasFerme"].enabled && cadenas["CadenasOuvert"].enabled);
            Assert.AreEqual("door 02 open", Bouton());
            Dire("door 02 open", true, "P-02 ouverte");
            yield return Attendre(3);
            Assert.AreEqual("door 02 close", Bouton());
            Assert.AreEqual("Ouverte.", ecran.Racine.Q<Label>("info").text);
            yield return Appuyer(Key.O);

            // Elle reste ouverte, et on entre puis on ressort.
            for (int i = 0; i < 60 * 15; i++) yield return null;
            Assert.IsTrue(porte.Ouverte);
            yield return Marcher(new Vector2(5, 6.5f), 270, 50);
            Assert.Less(Place.x, 3.2f, "bloqué à l'entrée de la chambre");
            yield return Marcher(new Vector2(2.6f, 6.5f), 90, 50);
            Assert.Greater(Place.x, 4.5f, "bloqué dans la chambre");

            // Elle attend qu'on s'écarte pour bouger, dans les deux sens.
            var collision = racine.Find("Meubles/Porte d'Elias").GetComponent<Collider>();
            elias.Placer(Monde(3.4f, 0.05f, 6.5f), 270, false);
            yield return null;
            Assert.IsFalse(porte.Fermer(), "se referme sur Elias");
            elias.Placer(Monde(5, 0.05f, 6.5f), 270, false);
            yield return Attendre(3);
            Assert.IsTrue(porte.Fermer());
            yield return Jusqua(() => !porte.Ouverte, 6, "refermée");
            Assert.AreEqual(4f, racine.InverseTransformPoint(collision.bounds.center).x, 0.01f);
            elias.Placer(Monde(3.4f, 0.05f, 6.5f), 90, false);
            yield return Attendre(3);
            porte.Ouvrir();
            yield return Attendre(120);
            Assert.AreEqual(4f, racine.InverseTransformPoint(collision.bounds.center).x, 0.01f, "la porte pousse Elias");
            elias.Placer(Monde(2.4f, 0.05f, 5), 90, false);
            yield return Jusqua(() => racine.InverseTransformPoint(collision.bounds.center).x < 3.6f, 6, "ouverte une fois la place libre");
        }

        [UnityTest]
        public IEnumerator Images_Du_Dressing()
        {
            if (string.IsNullOrEmpty(System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES"))) Assert.Ignore("seulement pendant les contrôles");
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            IEnumerator Voir(string nom, float x, float z, float angle, float bas)
            {
                elias.Placer(Monde(x, 0.05f, z), angle, false);
                yield return Baisser(bas);
                yield return Attendre(20);
                yield return PrendreAvecTexte(nom);
            }
            Groupe("Lampes de l'entrée").Allumer(true, true);
            yield return Voir("entree-coin", 6.3f, 4.6f, 248, 10);
            yield return Voir("entree-tableaux", 7.5f, 4, 35, 4);
            yield return Voir("dressing-ferme", 7.9f, 4.95f, 176, 10);
            yield return Voir("dressing-pres", 8.1f, 4.05f, 180, 4);
            var fond = Object.FindAnyObjectByType<FondSecret>();
            fond.Utiliser();
            yield return Attendre(40);
            yield return PrendreAvecTexte("dressing-glisse");
            yield return Jusqua(() => fond.Ouvert, 4, "fond ouvert");
            yield return Voir("dressing-ouvert", 7.9f, 4.95f, 176, 10);
        }

        [UnityTest, Timeout(170000)]
        public IEnumerator Images_De_Controle()
        {
            string dossier = System.Environment.GetEnvironmentVariable("BELHORIZON_CAPTURES");
            if (string.IsNullOrEmpty(dossier)) Assert.Ignore("seulement pendant les contrôles");
            var vue = Camera.main;
            void Prendre(string nom, int largeur, int hauteur)
            {
                var image = new RenderTexture(largeur, hauteur, 24);
                vue.targetTexture = image;
                vue.Render();
                RenderTexture.active = image;
                var texture = new Texture2D(largeur, hauteur);
                texture.ReadPixels(new Rect(0, 0, largeur, hauteur), 0, 0);
                File.WriteAllBytes(Path.Combine(dossier, nom + ".png"), texture.EncodeToPNG());
                RenderTexture.active = null;
                vue.targetTexture = null;
            }
            // Le réveil, vu par les yeux d'Elias.
            var moka = Object.FindAnyObjectByType<Moka>();
            var voyant = Groupe("Voyant de Moka");
            foreach (var (nom, x, z, angle) in new[] { ("noir-palier", 5.5f, 2.2f, 0f), ("noir-entree", 6.2f, 4.2f, 0f), ("noir-salon", 6.6f, 6.2f, 0f), ("noir-moka", 6.6f, 9.6f, 350f) })
            {
                elias.Placer(Monde(x, 0.05f, z), angle, false);
                yield return Jusqua(() => voyant.Puissance > 0, 3, "voyant");
                yield return null;
                Prendre(nom, 1200, 675);
            }
            yield return Jusqua(() => voyant.Puissance == 0, 3, "voyant éteint");
            yield return null;
            Prendre("noir-voyant-eteint", 1200, 675);
            moka.Utiliser();
            yield return Jusqua(() => elias.Installe, 3, "assis");
            moka.Valider();
            yield return Jusqua(() => moka.Lignes.childCount == 7, 20, "texte");
            Prendre("reveil-1", 1200, 675);
            yield return Jusqua(() => Groupe("Lampes de la chambre d'Elias").Puissance > 0.5f, 25, "lampes");
            Prendre("reveil-2", 1200, 675);
            yield return Jusqua(() => !moka.Demarre, 25, "prêt");
            Prendre("reveil-3", 1200, 675);
            for (int i = 0; i < 300; i++) yield return null;
            Prendre("reveil-4", 1200, 675);
            typeof(DeplacementElias).GetField("angleVertical", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic).SetValue(elias, 55f);
            yield return null;
            yield return null;
            Prendre("assis-bas", 1200, 675);
            var temoin = new GameObject("Témoin").AddComponent<Camera>();
            temoin.transform.position = elias.transform.position + elias.transform.rotation * new Vector3(1.7f, 1.5f, -0.5f);
            temoin.transform.LookAt(elias.transform.position + Vector3.up * 0.8f);
            var vraie = vue;
            vue = temoin;
            Prendre("assis-dehors", 1200, 675);
            vue = vraie;
            Object.Destroy(temoin.gameObject);
            moka.Utiliser();
            yield return Jusqua(() => !elias.EstAssis, 3, "debout");
            foreach (var (nom, x, z, angle, bas) in new[] { ("apres-salon", 6.6f, 6.2f, 0f, 10f), ("apres-telephone", 7f, 10.3f, 5f, 45f), ("apres-entree", 7, 9.5f, 185f, 10f) })
            {
                elias.Placer(Monde(x, 0.05f, z), angle, false);
                yield return Baisser(bas);
                yield return null;
                Prendre(nom, 1200, 675);
            }
            Object.FindAnyObjectByType<TelephonePose>().Utiliser();
            elias.Placer(Monde(6.6f, 0.05f, 7), 0, false);
            yield return Appuyer(Key.T);
            for (int i = 0; i < 40; i++) yield return null;
            Prendre("telephone-plan", 1200, 675);
            var piratage = Object.FindAnyObjectByType<Piratage>();
            var ouvert = Object.FindAnyObjectByType<Interfaces>().Ouvert;
            ouvert.Proposer("scan");
            yield return Jusqua(() => !ouvert.Occupe, 5, "scan");
            for (int i = 0; i < 5; i++) yield return null;
            Prendre("telephone-scan", 1200, 675);
            ouvert.Proposer("light salon on");
            yield return Jusqua(() => !ouvert.Occupe, 5, "light");
            piratage.Executer("ring RAD-01", Outil.Telephone);
            ouvert.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "RAD-01"), false);
            yield return Jusqua(() => Groupe("Lampe du salon").Puissance == 1, 8, "lampe");
            for (int i = 0; i < 30; i++) yield return null;
            Prendre("telephone-radio", 1200, 675);
            yield return Appuyer(Key.T);
            for (int i = 0; i < 40; i++) yield return null;

            // La pièce secrète.
            IEnumerator Voir(string nom, float x, float z, float angle, float bas)
            {
                elias.Placer(Monde(x, 0.05f, z), angle, false);
                yield return Baisser(bas);
                for (int i = 0; i < 40; i++) yield return null;
                Prendre(nom, 1200, 675);
            }
            var interfaces = Object.FindAnyObjectByType<Interfaces>();
            yield return Voir("secret-porte-elias", 5.4f, 7, 250, 8);
            yield return Voir("helene-salon", 6.2f, 8.9f, 72, 6);
            yield return Voir("helene-porte", 7.9f, 9.6f, 80, 14);
            yield return Voir("secret-penderie", 7.9f, 4.95f, 178, 14);
            yield return Voir("secret-cable", 8.1f, 4.3f, 178, 50);
            yield return Voir("secret-signal", 7.9f, 4.35f, 178, 10);
            yield return Appuyer(Key.T);
            for (int i = 0; i < 40; i++) yield return null;
            Prendre("secret-signal", 1200, 675);
            yield return Appuyer(Key.T);
            var fond = Object.FindAnyObjectByType<FondSecret>();
            fond.Utiliser();
            for (int i = 0; i < 48; i++) yield return null;
            Prendre("secret-glisse", 1200, 675);
            yield return Jusqua(() => fond.Ouvert, 3, "fond ouvert");
            yield return Voir("secret-ouvert", 7.9f, 4.35f, 178, 10);
            yield return Voir("secret-atelier", 8.1f, 2.7f, 130, 14);
            Object.FindAnyObjectByType<OrdinateurPose>().Utiliser();
            yield return Appuyer(Key.O);
            for (int i = 0; i < 40; i++) yield return null;
            Prendre("ordi-atelier", 1200, 675);
            yield return Appuyer(Key.O);
            elias.Placer(Monde(8.5f, 0.05f, 10.8f), 0, false);
            yield return Appuyer(Key.O);
            piratage.Brancher();
            interfaces.Ouvert.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "P-02"), false);
            for (int i = 0; i < 40; i++) yield return null;
            Prendre("ordi-branche", 1200, 675);
            piratage.Executer("info p-02", Outil.Ordinateur);
            interfaces.Ouvert.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "P-02"), true);
            for (int i = 0; i < 10; i++) yield return null;
            Prendre("chambre-info", 1200, 675);
            piratage.Executer("read elias.txt", Outil.Ordinateur);
            interfaces.Ouvert.Plan.Choisir(piratage.Appareils.Single(a => a.Id == "MOK-01"), false);
            for (int i = 0; i < 10; i++) yield return null;
            Prendre("chambre-message", 1200, 675);
            yield return Appuyer(Key.O);
            yield return Voir("chambre-photo", 2.2f, 8.2f, 0, 48);
            yield return Voir("chambre-photo-entree", 3.4f, 9.6f, 245, 38);
            yield return Voir("chambre-fermee", 5.1f, 6.9f, 262, 22);
            piratage.Executer("scan", Outil.Ordinateur);
            var porte = Appareil("P-02").GetComponent<PorteBattante>();
            porte.Identifier("1406");
            porte.Ouvrir();
            for (int i = 0; i < 40; i++) yield return null;
            Prendre("chambre-souvre", 1200, 675);
            yield return Attendre(80);
            Prendre("chambre-ouverte", 1200, 675);
            yield return Voir("chambre-dedans", 1.9f, 5, 45, 8);
            yield return Appuyer(Key.O);
            yield return Appuyer(Key.O);
            for (int i = 0; i < 40; i++) yield return null;

            // Puis toutes les pièces, lampe du salon comprise.
            Groupe("Lampe du salon").Allumer(true, true);
            vue.transform.SetParent(null);
            foreach (var (nom, x, z, angle) in new[] { ("appart-depart", 5.5f, 2.2f, 0f), ("appart-salon", 6.5f, 6, 0f), ("salon-moka", 6.3f, 9.9f, 0f), ("salon-lampe", 7.6f, 10.4f, 215f), ("salon-enquete", 6.2f, 7.1f, 90f), ("salon-canape", 7.9f, 9.6f, 235f), ("salon-table", 6.9f, 6.6f, 345f), ("appart-elias", 3.6f, 6.5f, 215f), ("appart-entree", 5.2f, 4.9f, 140f), ("entree-penderie", 7.9f, 5.1f, 178f), ("entree-interphone", 6.4f, 4.7f, 240f), ("entree-fond", 8.5f, 3.95f, 285f), ("entree-depuis-salon", 6.5f, 7.2f, 180f), ("appart-escalier", 5, 2.2f, 262f),
                ("cuisine-1", 4.7f, 9.9f, 270f), ("cuisine-2", 3.5f, 8.1f, 325f), ("cuisine-3", 3.3f, 10.8f, 222f), ("elias-1", 3.6f, 6.6f, 215f), ("elias-2", 1.9f, 6, 155f), ("elias-3", 3.4f, 4.4f, 318f),
                ("helene-1", 9.4f, 9.9f, 95f), ("helene-2", 12.5f, 8.2f, 312f), ("helene-3", 11.8f, 9.6f, 222f), ("bain-1", 9.5f, 4.4f, 75f), ("bain-2", 11.6f, 6.4f, 150f), ("bain-3", 12.3f, 4.6f, 300f),
                ("palier-1", 3.9f, 1.9f, 95f), ("palier-2", 6, 1.9f, 255f), ("atelier-1", 8.1f, 2.6f, 135f), ("atelier-2", 8.2f, 0.9f, 72f), ("atelier-3", 10.7f, 1.1f, 285f) })
            {
                vue.transform.SetPositionAndRotation(Monde(x, 1.65f, z), Quaternion.Euler(18, angle, 0));
                Prendre(nom, 1200, 675);
                yield return null;
            }
            vue.transform.SetPositionAndRotation(Monde(0.7f, 0.15f, 0.8f), Quaternion.Euler(18, 75, 0));
            Prendre("palier-3", 1200, 675);
            foreach (var (nom, x, y, z, angle, bas) in new[] { ("pres-rampe", 4.2f, 1.65f, 2.3f, 227f, 32f), ("pres-rampe-escalier", 2.6f, 1.1f, 2.3f, 130f, 8f), ("pres-interphone", 5, 1.65f, 4.3f, 206f, 14f), ("pres-bol", 4.65f, 1.25f, 3.75f, 209f, 50f),
                ("pres-sac", 4.95f, 1.65f, 4.75f, 270f, 15f), ("pres-casserole", 2.5f, 1.65f, 11.1f, 350f, 48f), ("pres-bols", 1.9f, 1.8f, 8.4f, 180f, 20f), ("pres-fruits", 2.9f, 1.4f, 9.8f, 207f, 45f) })
            {
                vue.transform.SetPositionAndRotation(Monde(x, y, z), Quaternion.Euler(bas, angle, 0));
                Prendre(nom, 1200, 675);
                yield return null;
            }
            racine.Find("Plafonds").gameObject.SetActive(false);
            vue.orthographic = true;
            vue.orthographicSize = 6.4f;
            vue.nearClipPlane = 12.6f; // coupe juste sous le plafond
            vue.transform.SetPositionAndRotation(Monde(6.5f, 15, 6), Quaternion.Euler(90, 0, 0));
            Prendre("appart-plan", 1500, 1400);
        }
    }
}

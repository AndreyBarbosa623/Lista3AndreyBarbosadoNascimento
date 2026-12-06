from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase

from apps.groups.models import Group
from apps.journeys.models import Journey
from apps.spells.models import Spell

from .models import Hero


class HeroModelUnitTests(TestCase):
    def setUp(self):
        self.journey_one = Journey.objects.create(name="Jornada 1")
        self.journey_two = Journey.objects.create(name="Jornada 2")
        self.group_one = Group.objects.create(name="Guerreiros")
        self.group_two = Group.objects.create(name="Magos")
        self.fireball = Spell.objects.create(name="Bola de Fogo", base_value=7)
        self.heal = Spell.objects.create(name="Cura", spell_type=Spell.SpellType.HEAL)

    def test_criacao_valida_de_heroi(self):
        hero = Hero.objects.create(
            name="Thorin",
            group=self.group_one,
            journey=self.journey_one,
            power_bonus=3,
        )
        self.assertIsNotNone(hero.pk)
        self.assertEqual(hero.name, "Thorin")
        self.assertEqual(hero.power_bonus, 3)

    def test_representacao_em_string_do_heroi(self):
        hero = Hero.objects.create(
            name="Lyra",
            group=self.group_one,
            journey=self.journey_one,
        )
        self.assertEqual(str(hero), "Lyra")

    def test_rejeicao_de_nome_vazio_ou_invalido(self):
        hero = Hero(
            name="",
            group=self.group_one,
            journey=self.journey_one,
        )
        with self.assertRaises(ValidationError):
            hero.full_clean()

    def test_power_bonus_padrao_e_positivo(self):
        hero_default = Hero.objects.create(
            name="Kael",
            group=self.group_one,
            journey=self.journey_one,
        )
        hero_bonus = Hero.objects.create(
            name="Vex",
            group=self.group_two,
            journey=self.journey_one,
            power_bonus=5,
        )
        self.assertEqual(hero_default.power_bonus, 0)
        self.assertEqual(hero_bonus.power_bonus, 5)

    def test_power_bonus_negativo(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Hero.objects.create(
                    name="Dusk",
                    group=self.group_one,
                    journey=self.journey_one,
                    power_bonus=-2,
                )

    def test_unicidade_por_equipe_e_jornada_no_modelo(self):
        Hero.objects.create(
            name="Primeiro",
            group=self.group_one,
            journey=self.journey_one,
        )
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Hero.objects.create(
                    name="Segundo",
                    group=self.group_one,
                    journey=self.journey_one,
                )

    def test_atualizacao_de_atributos_do_heroi(self):
        hero = Hero.objects.create(
            name="Rowan",
            group=self.group_one,
            journey=self.journey_one,
            power_bonus=1,
        )
        hero.name = "Rowan Mestre"
        hero.power_bonus = 4
        hero.save()
        hero.refresh_from_db()
        self.assertEqual(hero.name, "Rowan Mestre")
        self.assertEqual(hero.power_bonus, 4)

    def test_exclusao_de_heroi(self):
        hero = Hero.objects.create(
            name="Talia",
            group=self.group_one,
            journey=self.journey_one,
        )
        hero_id = hero.pk
        hero.delete()
        self.assertFalse(Hero.objects.filter(pk=hero_id).exists())

    def test_associacao_e_remocao_de_feiticos(self):
        hero = Hero.objects.create(
            name="Morgan",
            group=self.group_one,
            journey=self.journey_one,
        )
        hero.spells.set([self.fireball, self.heal])
        self.assertEqual(hero.spells.count(), 2)
        hero.spells.remove(self.fireball)
        self.assertEqual(list(hero.spells.values_list("name", flat=True)), ["Cura"])

    def test_filtragem_por_jornada_e_grupo(self):
        hero_a = Hero.objects.create(
            name="Aldric",
            group=self.group_one,
            journey=self.journey_one,
        )
        Hero.objects.create(
            name="Bram",
            group=self.group_two,
            journey=self.journey_two,
        )
        resultados = Hero.objects.filter(journey=self.journey_one, group=self.group_one)
        self.assertEqual(list(resultados), [hero_a])
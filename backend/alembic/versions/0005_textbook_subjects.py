"""textbooks belong to a subject; Bosnian chapter names are stored"""

import sqlalchemy as sa
from alembic import op

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None

# Backfill for the one textbook imported before names were stored.
CHAPTERS_BS = {
    "Cell Injury, Cell Death, and Adaptations": "Oštećenje ćelije, ćelijska smrt i adaptacije",
    "Inflammation and Repair": "Upala i reparacija",
    "Hemodynamic Disorders, Thromboembolism, and Shock": "Hemodinamski poremećaji, tromboembolija i šok",
    "Genetic and Pediatric Diseases": "Genetske i pedijatrijske bolesti",
    "Diseases of the Immune System": "Bolesti imunog sistema",
    "Neoplasia": "Neoplazije",
    "Environmental and Nutritional Diseases": "Bolesti okoliša i ishrane",
    "Blood Vessels": "Krvni sudovi",
    "Heart": "Srce",
    "Hematopoietic and Lymphoid Systems": "Hematopoetski i limfni sistem",
    "Lung": "Pluća",
    "Kidney": "Bubreg",
    "Oral Cavity and Gastrointestinal Tract": "Usna šupljina i gastrointestinalni trakt",
    "Liver and Gallbladder": "Jetra i žučna kesa",
    "Pancreas": "Pankreas",
    "Male Genital System and Lower Urinary Tract": "Muški polni sistem i donji urinarni trakt",
    "Female Genital System and Breast": "Ženski polni sistem i dojka",
    "Endocrine System": "Endokrini sistem",
    "Bones, Joints, and Soft Tissue Tumors": "Kosti, zglobovi i tumori mekih tkiva",
    "Peripheral Nerves and Muscles": "Periferni živci i mišići",
    "Central Nervous System and Eye": "Centralni nervni sistem i oko",
    "Skin": "Koža",
}


def upgrade():
    op.add_column("book_sections", sa.Column("chapter_title_bs", sa.String))
    for english, bosnian in CHAPTERS_BS.items():
        op.execute(sa.text("UPDATE book_sections SET chapter_title_bs = :bs WHERE chapter_title = :en")
                   .bindparams(bs=bosnian, en=english))
    op.execute("UPDATE indexed_books SET subject = 'patologija' WHERE subject IS NULL "
               "AND content_hash IN (SELECT book_hash FROM book_sections)")


def downgrade():
    op.drop_column("book_sections", "chapter_title_bs")

def remove_duplicates(spells):
    spell_set = set()
    spell_list = []
    for spell in spells:
        spell_set.add(spell)
    for spell in spell_set:
        spell_list.append(spell)
    return spell_list
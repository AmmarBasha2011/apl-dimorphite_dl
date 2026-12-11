"""مولّد تلقائياً — مكتبة dimorphite_dl لـ APL.

مكتبة dimorphite_dl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dimorphite_dl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIMORPHITE_DL_FUNCS = {
    "ديمورفيت_دل_بروتونات_بيانات_P_كا_بيانات": "dimorphite_dl.protonate.data.PKaData",
    "ديمورفيت_دل_بروتونات_بيانات_P_كا_بيانات_جلب_سوبستروكتوريس": "dimorphite_dl.protonate.data.PKaData.get_substructures",
    "ديمورفيت_دل_بروتونات_تشانج_بروتونات_سيت": "dimorphite_dl.protonate.change.protonate_site",
    "ديمورفيت_دل_بروتونات_تشانج_تشارج_سجل_بروبابيليتيس": "dimorphite_dl.protonate.change.charge_log_probabilities",
    "ديمورفيت_دل_بروتونات_تشانج_سجل_10_واحد_زائد_بو_10": "dimorphite_dl.protonate.change.log10_one_plus_pow10",
    "ديمورفيت_دل_بروتونات_تشانج_سيت_سجل_بروبابيليتيس": "dimorphite_dl.protonate.change.site_log_probabilities",
    "ديمورفيت_دل_بروتونات_تشانج_ضبط_بروتوناتيون_تشارج": "dimorphite_dl.protonate.change.set_protonation_charge",
    "ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور": "dimorphite_dl.protonate.detect.ProtonationSiteDetector",
    "ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور_جد_سيتيس": "dimorphite_dl.protonate.detect.ProtonationSiteDetector.find_sites",
    "ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور_جلب_إحصاءات": "dimorphite_dl.protonate.detect.ProtonationSiteDetector.get_stats",
    "ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور_ريسيت_إحصاءات": "dimorphite_dl.protonate.detect.ProtonationSiteDetector.reset_stats",
    "ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتيون_خطأ": "dimorphite_dl.protonate.detect.ProtonationSiteDetectionError",
    "ديمورفيت_دل_بروتونات_ديتيكت_جد": "dimorphite_dl.protonate.detect.find",
    "ديمورفيت_دل_بروتونات_ديتيكت_كانونيكاليز_سميليس_قائمة": "dimorphite_dl.protonate.detect.canonicalize_smiles_list",
    "ديمورفيت_دل_بروتونات_ريسولتس_بروتوناتيون_إحصاءات": "dimorphite_dl.protonate.results.ProtonationStats",
    "ديمورفيت_دل_بروتونات_ريسولتس_بروتوناتيون_نتيجة": "dimorphite_dl.protonate.results.ProtonationResult",
    "ديمورفيت_دل_بروتونات_ريسولتس_بروتوناتيون_نتيجة_إلى_نص": "dimorphite_dl.protonate.results.ProtonationResult.to_string",
    "ديمورفيت_دل_بروتونات_سيت_P_كا_داتوم": "dimorphite_dl.protonate.site.PKaDatum",
    "ديمورفيت_دل_بروتونات_سيت_P_كا_داتوم_جلب_حالة": "dimorphite_dl.protonate.site.PKaDatum.get_state",
    "ديمورفيت_دل_بروتونات_سيت_إنشاء_بروتوناتيون_سيت_ساف": "dimorphite_dl.protonate.site.create_protonation_site_safe",
    "ديمورفيت_دل_بروتونات_سيت_إنشاء_بكا_داتوم_ساف": "dimorphite_dl.protonate.site.create_pka_datum_safe",
    "ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_حالة": "dimorphite_dl.protonate.site.ProtonationState",
    "ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_حالة_إلى_نص": "dimorphite_dl.protonate.site.ProtonationState.to_str",
    "ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_حالة_جلب_تشارجيس": "dimorphite_dl.protonate.site.ProtonationState.get_charges",
    "ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت": "dimorphite_dl.protonate.site.ProtonationSite",
    "ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت_جلب_ستاتيس": "dimorphite_dl.protonate.site.ProtonationSite.get_states",
    "ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت_جلب_فريد_ستاتيس": "dimorphite_dl.protonate.site.ProtonationSite.get_unique_states",
    "ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت_هل_فاليد": "dimorphite_dl.protonate.site.ProtonationSite.is_valid",
    "ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم": "dimorphite_dl.protonate.site.SubstructureDatum",
    "ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_جلب_بكا_عدد": "dimorphite_dl.protonate.site.SubstructureDatum.get_pka_count",
    "ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_هل_فاليد_فور_ماتشينج": "dimorphite_dl.protonate.site.SubstructureDatum.is_valid_for_matching",
    "ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_يملك_بكا_بيانات": "dimorphite_dl.protonate.site.SubstructureDatum.has_pka_data",
    "ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_يملك_فاليد_باتيرن": "dimorphite_dl.protonate.site.SubstructureDatum.has_valid_pattern",
    "ديمورفيت_دل_بروتونات_سيت_فاليدات_ف_مدى": "dimorphite_dl.protonate.site.validate_ph_range",
    "ديمورفيت_دل_بروتونات_شغّل_بروتونات": "dimorphite_dl.protonate.run.Protonate",
    "ديمورفيت_دل_بروتونات_شغّل_بروتونات_إلى_قائمة": "dimorphite_dl.protonate.run.Protonate.to_list",
    "ديمورفيت_دل_بروتونات_شغّل_بروتونات_تدفق_كل": "dimorphite_dl.protonate.run.Protonate.stream_all",
    "ديمورفيت_دل_بروتونات_شغّل_بروتونات_جلب_إحصاءات": "dimorphite_dl.protonate.run.Protonate.get_stats",
    "ديمورفيت_دل_بروتونات_شغّل_بروتونات_ريسيت_إحصاءات": "dimorphite_dl.protonate.run.Protonate.reset_stats",
    "ديمورفيت_دل_بروتونات_شغّل_بروتونات_سميليس": "dimorphite_dl.protonate.run.protonate_smiles",
    "ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_إحصاءات": "dimorphite_dl.protonate.run.ProtonationStats",
    "ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_خطأ": "dimorphite_dl.protonate.run.ProtonationError",
    "ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_نتيجة": "dimorphite_dl.protonate.run.ProtonationResult",
    "ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_نتيجة_إلى_نص": "dimorphite_dl.protonate.run.ProtonationResult.to_string",
    "ديمورفيت_دل_كلي_شغّل_كلي": "dimorphite_dl.cli.run_cli",
    "ديمورفيت_دل_مول_موليكول_ريكورد": "dimorphite_dl.mol.MoleculeRecord",
    "ديمورفيت_دل_مول_موليكول_ريكورد_أضف_هيدروجينس": "dimorphite_dl.mol.MoleculeRecord.add_hydrogens",
    "ديمورفيت_دل_مول_موليكول_ريكورد_إلى_مول": "dimorphite_dl.mol.MoleculeRecord.to_mol",
    "ديمورفيت_دل_مول_موليكول_ريكورد_إلى_مول_سيلينسيد": "dimorphite_dl.mol.MoleculeRecord.to_mol_silenced",
    "ديمورفيت_دل_مول_موليكول_ريكورد_إلى_مول_ويث_هس": "dimorphite_dl.mol.MoleculeRecord.to_mol_with_hs",
    "ديمورفيت_دل_مول_موليكول_ريكورد_احذف_هيدروجينس": "dimorphite_dl.mol.MoleculeRecord.remove_hydrogens",
    "ديمورفيت_دل_مول_موليكول_ريكورد_انسخ": "dimorphite_dl.mol.MoleculeRecord.copy",
    "ديمورفيت_دل_مول_موليكول_ريكورد_بروتيكت_اتومس": "dimorphite_dl.mol.MoleculeRecord.protect_atoms",
    "ديمورفيت_دل_مول_موليكول_ريكورد_بروسيس_ازيديس": "dimorphite_dl.mol.MoleculeRecord.process_azides",
    "ديمورفيت_دل_مول_موليكول_ريكورد_بريبار_فور_بروتوناتيون": "dimorphite_dl.mol.MoleculeRecord.prepare_for_protonation",
    "ديمورفيت_دل_مول_موليكول_ريكورد_جلب_اتوم_عدد": "dimorphite_dl.mol.MoleculeRecord.get_atom_count",
    "ديمورفيت_دل_مول_موليكول_ريكورد_جلب_سوبستروكتور_مطابقات": "dimorphite_dl.mol.MoleculeRecord.get_substructure_matches",
    "ديمورفيت_دل_مول_موليكول_ريكورد_جلب_كانونيكال_سميليس": "dimorphite_dl.mol.MoleculeRecord.get_canonical_smiles",
    "ديمورفيت_دل_مول_موليكول_ريكورد_جلب_نيوتراليزيد": "dimorphite_dl.mol.MoleculeRecord.get_neutralized",
    "ديمورفيت_دل_مول_موليكول_ريكورد_جلب_هيفي_اتوم_عدد": "dimorphite_dl.mol.MoleculeRecord.get_heavy_atom_count",
    "ديمورفيت_دل_مول_موليكول_ريكورد_حدّث_سميليس_فروم_مول": "dimorphite_dl.mol.MoleculeRecord.update_smiles_from_mol",
    "ديمورفيت_دل_مول_موليكول_ريكورد_ريفريش_مول_فروم_سميليس": "dimorphite_dl.mol.MoleculeRecord.refresh_mol_from_smiles",
    "ديمورفيت_دل_مول_موليكول_ريكورد_ماك_كانونيكال": "dimorphite_dl.mol.MoleculeRecord.make_canonical",
    "ديمورفيت_دل_مول_موليكول_ريكورد_نيوتراليز": "dimorphite_dl.mol.MoleculeRecord.neutralize",
    "ديمورفيت_دل_مول_موليكول_ريكورد_هل_اتوم_بروتيكتيد": "dimorphite_dl.mol.MoleculeRecord.is_atom_protected",
    "ديمورفيت_دل_مول_موليكول_ريكورد_هل_فاليد": "dimorphite_dl.mol.MoleculeRecord.is_valid",
    "ديمورفيت_دل_مول_موليكول_ريكورد_ونبروتيكت_اتومس": "dimorphite_dl.mol.MoleculeRecord.unprotect_atoms",
    "ديمورفيت_دل_مول_موليكول_ريكورد_يملك_سوبستروكتور": "dimorphite_dl.mol.MoleculeRecord.has_substructure",
    "ديمورفيت_دل_نيوتراليز_امسح_يكستشانجيبل_ه_يسوتوبيس": "dimorphite_dl.neutralize.clear_exchangeable_h_isotopes",
    "ديمورفيت_دل_نيوتراليز_ريكتيون_ريجيستري": "dimorphite_dl.neutralize.ReactionRegistry",
    "ديمورفيت_دل_نيوتراليز_ريكتيون_ريجيستري_نيوتراليز": "dimorphite_dl.neutralize.ReactionRegistry.neutralize",
    "ديمورفيت_دل_نيوتراليز_موليكول_نيوتراليزير": "dimorphite_dl.neutralize.MoleculeNeutralizer",
    "ديمورفيت_دل_نيوتراليز_موليكول_نيوتراليزير_نيوتراليز_سميليس": "dimorphite_dl.neutralize.MoleculeNeutralizer.neutralize_smiles",
    "ديمورفيت_دل_نيوتراليز_نيوتراليزاتيون_ريكتيون": "dimorphite_dl.neutralize.NeutralizationReaction",
    "ديمورفيت_دل_نيوتراليز_نيوتراليزاتيون_ريكتيون_ابلي": "dimorphite_dl.neutralize.NeutralizationReaction.apply",
    "ديمورفيت_دل_نيوتراليز_نيوتراليزاتيون_ريكتيون_مطابقات": "dimorphite_dl.neutralize.NeutralizationReaction.matches",
    "ديمورفيت_دل_ينابل_تسجيل": "dimorphite_dl.enable_logging",
    "ديمورفيت_دل_يو_بروسيس_سميليس_ملف": "dimorphite_dl.io.process_smiles_file",
    "ديمورفيت_دل_يو_تدفق_سميليس": "dimorphite_dl.io.stream_smiles",
    "ديمورفيت_دل_يو_سميليس_بروسيسور": "dimorphite_dl.io.SMILESProcessor",
    "ديمورفيت_دل_يو_سميليس_بروسيسور_تدفق": "dimorphite_dl.io.SMILESProcessor.stream",
    "ديمورفيت_دل_يو_سميليس_بروسيسور_تدفق_باتشيس": "dimorphite_dl.io.SMILESProcessor.stream_batches",
    "ديمورفيت_دل_يو_سميليس_بروسيسور_جلب_إحصاءات": "dimorphite_dl.io.SMILESProcessor.get_stats",
    "ديمورفيت_دل_يو_سميليس_تدفق_خطأ": "dimorphite_dl.io.SMILESStreamError",
    "ديمورفيت_دل_يو_سميليس_ريكورد": "dimorphite_dl.io.SMILESRecord",
    "ديمورفيت_دل_يو_سميليس_فاليداتيون_خطأ": "dimorphite_dl.io.SMILESValidationError",
}

DIMORPHITE_DL_CONSTS = {
    "ديمورفيت_دل_LOG_فورمات": "dimorphite_dl.LOG_FORMAT",
    "ديمورفيت_دل_نيوتراليز_نيوتراليز_باسيس_PER_ATOM": "dimorphite_dl.neutralize.NEUTRALIZE_PASSES_PER_ATOM",
}

IMPORT_MODULES = ['dimorphite_dl', 'dimorphite_dl.cli', 'dimorphite_dl.io', 'dimorphite_dl.mol', 'dimorphite_dl.neutralize', 'dimorphite_dl.protonate.change', 'dimorphite_dl.protonate.data', 'dimorphite_dl.protonate.detect', 'dimorphite_dl.protonate.results', 'dimorphite_dl.protonate.run', 'dimorphite_dl.protonate.site']
IMPORT_CHECK = r"(?<![\w.])(?:dimorphite_dl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIMORPHITE_DL_HELP = [
    "# dimorphite_dl - مكتبة dimorphite_dl للغة APL",
]

_DIMORPHITE_DL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dimorphite_dl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIMORPHITE_DL_CONSTS:
        return DIMORPHITE_DL_CONSTS[word]
    if word in DIMORPHITE_DL_FUNCS:
        return DIMORPHITE_DL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIMORPHITE_DL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIMORPHITE_DL_TOKEN.sub(_dimorphite_dl_replace, text)

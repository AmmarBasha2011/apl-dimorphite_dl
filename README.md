# مكتبة dimorphite_dl للغة APL

مكتبة dimorphite_dl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dimorphite_dl`.

## التثبيت

```
عمار مكتبة تحميل dimorphite_dl
```

أو من داخل مشروعك:

```apl
استورد dimorphite_dl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dimorphite_dl`، فلازم تكون متسطبة:

```
pip install dimorphite_dl
```

## الكلمات اللي بتضيفها

**88 عنصراً عربياً** (الدوال: 86، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديمورفيت_دل_بروتونات_بيانات_P_كا_بيانات` | `dimorphite_dl.protonate.data.PKaData` | دالة |
| `ديمورفيت_دل_بروتونات_بيانات_P_كا_بيانات_جلب_سوبستروكتوريس` | `dimorphite_dl.protonate.data.PKaData.get_substructures` | دالة |
| `ديمورفيت_دل_بروتونات_تشانج_بروتونات_سيت` | `dimorphite_dl.protonate.change.protonate_site` | دالة |
| `ديمورفيت_دل_بروتونات_تشانج_تشارج_سجل_بروبابيليتيس` | `dimorphite_dl.protonate.change.charge_log_probabilities` | دالة |
| `ديمورفيت_دل_بروتونات_تشانج_سجل_10_واحد_زائد_بو_10` | `dimorphite_dl.protonate.change.log10_one_plus_pow10` | دالة |
| `ديمورفيت_دل_بروتونات_تشانج_سيت_سجل_بروبابيليتيس` | `dimorphite_dl.protonate.change.site_log_probabilities` | دالة |
| `ديمورفيت_دل_بروتونات_تشانج_ضبط_بروتوناتيون_تشارج` | `dimorphite_dl.protonate.change.set_protonation_charge` | دالة |
| `ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور` | `dimorphite_dl.protonate.detect.ProtonationSiteDetector` | دالة |
| `ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور_جد_سيتيس` | `dimorphite_dl.protonate.detect.ProtonationSiteDetector.find_sites` | دالة |
| `ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور_جلب_إحصاءات` | `dimorphite_dl.protonate.detect.ProtonationSiteDetector.get_stats` | دالة |
| `ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتور_ريسيت_إحصاءات` | `dimorphite_dl.protonate.detect.ProtonationSiteDetector.reset_stats` | دالة |
| `ديمورفيت_دل_بروتونات_ديتيكت_بروتوناتيون_سيت_ديتيكتيون_خطأ` | `dimorphite_dl.protonate.detect.ProtonationSiteDetectionError` | دالة |
| `ديمورفيت_دل_بروتونات_ديتيكت_جد` | `dimorphite_dl.protonate.detect.find` | دالة |
| `ديمورفيت_دل_بروتونات_ديتيكت_كانونيكاليز_سميليس_قائمة` | `dimorphite_dl.protonate.detect.canonicalize_smiles_list` | دالة |
| `ديمورفيت_دل_بروتونات_ريسولتس_بروتوناتيون_إحصاءات` | `dimorphite_dl.protonate.results.ProtonationStats` | دالة |
| `ديمورفيت_دل_بروتونات_ريسولتس_بروتوناتيون_نتيجة` | `dimorphite_dl.protonate.results.ProtonationResult` | دالة |
| `ديمورفيت_دل_بروتونات_ريسولتس_بروتوناتيون_نتيجة_إلى_نص` | `dimorphite_dl.protonate.results.ProtonationResult.to_string` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_P_كا_داتوم` | `dimorphite_dl.protonate.site.PKaDatum` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_P_كا_داتوم_جلب_حالة` | `dimorphite_dl.protonate.site.PKaDatum.get_state` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_إنشاء_بروتوناتيون_سيت_ساف` | `dimorphite_dl.protonate.site.create_protonation_site_safe` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_إنشاء_بكا_داتوم_ساف` | `dimorphite_dl.protonate.site.create_pka_datum_safe` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_حالة` | `dimorphite_dl.protonate.site.ProtonationState` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_حالة_إلى_نص` | `dimorphite_dl.protonate.site.ProtonationState.to_str` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_حالة_جلب_تشارجيس` | `dimorphite_dl.protonate.site.ProtonationState.get_charges` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت` | `dimorphite_dl.protonate.site.ProtonationSite` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت_جلب_ستاتيس` | `dimorphite_dl.protonate.site.ProtonationSite.get_states` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت_جلب_فريد_ستاتيس` | `dimorphite_dl.protonate.site.ProtonationSite.get_unique_states` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_بروتوناتيون_سيت_هل_فاليد` | `dimorphite_dl.protonate.site.ProtonationSite.is_valid` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم` | `dimorphite_dl.protonate.site.SubstructureDatum` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_جلب_بكا_عدد` | `dimorphite_dl.protonate.site.SubstructureDatum.get_pka_count` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_هل_فاليد_فور_ماتشينج` | `dimorphite_dl.protonate.site.SubstructureDatum.is_valid_for_matching` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_يملك_بكا_بيانات` | `dimorphite_dl.protonate.site.SubstructureDatum.has_pka_data` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_سوبستروكتور_داتوم_يملك_فاليد_باتيرن` | `dimorphite_dl.protonate.site.SubstructureDatum.has_valid_pattern` | دالة |
| `ديمورفيت_دل_بروتونات_سيت_فاليدات_ف_مدى` | `dimorphite_dl.protonate.site.validate_ph_range` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتونات` | `dimorphite_dl.protonate.run.Protonate` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتونات_إلى_قائمة` | `dimorphite_dl.protonate.run.Protonate.to_list` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتونات_تدفق_كل` | `dimorphite_dl.protonate.run.Protonate.stream_all` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتونات_جلب_إحصاءات` | `dimorphite_dl.protonate.run.Protonate.get_stats` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتونات_ريسيت_إحصاءات` | `dimorphite_dl.protonate.run.Protonate.reset_stats` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتونات_سميليس` | `dimorphite_dl.protonate.run.protonate_smiles` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_إحصاءات` | `dimorphite_dl.protonate.run.ProtonationStats` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_خطأ` | `dimorphite_dl.protonate.run.ProtonationError` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_نتيجة` | `dimorphite_dl.protonate.run.ProtonationResult` | دالة |
| `ديمورفيت_دل_بروتونات_شغّل_بروتوناتيون_نتيجة_إلى_نص` | `dimorphite_dl.protonate.run.ProtonationResult.to_string` | دالة |
| `ديمورفيت_دل_كلي_شغّل_كلي` | `dimorphite_dl.cli.run_cli` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد` | `dimorphite_dl.mol.MoleculeRecord` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_أضف_هيدروجينس` | `dimorphite_dl.mol.MoleculeRecord.add_hydrogens` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_إلى_مول` | `dimorphite_dl.mol.MoleculeRecord.to_mol` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_إلى_مول_سيلينسيد` | `dimorphite_dl.mol.MoleculeRecord.to_mol_silenced` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_إلى_مول_ويث_هس` | `dimorphite_dl.mol.MoleculeRecord.to_mol_with_hs` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_احذف_هيدروجينس` | `dimorphite_dl.mol.MoleculeRecord.remove_hydrogens` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_انسخ` | `dimorphite_dl.mol.MoleculeRecord.copy` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_بروتيكت_اتومس` | `dimorphite_dl.mol.MoleculeRecord.protect_atoms` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_بروسيس_ازيديس` | `dimorphite_dl.mol.MoleculeRecord.process_azides` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_بريبار_فور_بروتوناتيون` | `dimorphite_dl.mol.MoleculeRecord.prepare_for_protonation` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_جلب_اتوم_عدد` | `dimorphite_dl.mol.MoleculeRecord.get_atom_count` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_جلب_سوبستروكتور_مطابقات` | `dimorphite_dl.mol.MoleculeRecord.get_substructure_matches` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_جلب_كانونيكال_سميليس` | `dimorphite_dl.mol.MoleculeRecord.get_canonical_smiles` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_جلب_نيوتراليزيد` | `dimorphite_dl.mol.MoleculeRecord.get_neutralized` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_جلب_هيفي_اتوم_عدد` | `dimorphite_dl.mol.MoleculeRecord.get_heavy_atom_count` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_حدّث_سميليس_فروم_مول` | `dimorphite_dl.mol.MoleculeRecord.update_smiles_from_mol` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_ريفريش_مول_فروم_سميليس` | `dimorphite_dl.mol.MoleculeRecord.refresh_mol_from_smiles` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_ماك_كانونيكال` | `dimorphite_dl.mol.MoleculeRecord.make_canonical` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_نيوتراليز` | `dimorphite_dl.mol.MoleculeRecord.neutralize` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_هل_اتوم_بروتيكتيد` | `dimorphite_dl.mol.MoleculeRecord.is_atom_protected` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_هل_فاليد` | `dimorphite_dl.mol.MoleculeRecord.is_valid` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_ونبروتيكت_اتومس` | `dimorphite_dl.mol.MoleculeRecord.unprotect_atoms` | دالة |
| `ديمورفيت_دل_مول_موليكول_ريكورد_يملك_سوبستروكتور` | `dimorphite_dl.mol.MoleculeRecord.has_substructure` | دالة |
| `ديمورفيت_دل_نيوتراليز_امسح_يكستشانجيبل_ه_يسوتوبيس` | `dimorphite_dl.neutralize.clear_exchangeable_h_isotopes` | دالة |
| `ديمورفيت_دل_نيوتراليز_ريكتيون_ريجيستري` | `dimorphite_dl.neutralize.ReactionRegistry` | دالة |
| `ديمورفيت_دل_نيوتراليز_ريكتيون_ريجيستري_نيوتراليز` | `dimorphite_dl.neutralize.ReactionRegistry.neutralize` | دالة |
| `ديمورفيت_دل_نيوتراليز_موليكول_نيوتراليزير` | `dimorphite_dl.neutralize.MoleculeNeutralizer` | دالة |
| `ديمورفيت_دل_نيوتراليز_موليكول_نيوتراليزير_نيوتراليز_سميليس` | `dimorphite_dl.neutralize.MoleculeNeutralizer.neutralize_smiles` | دالة |
| `ديمورفيت_دل_نيوتراليز_نيوتراليزاتيون_ريكتيون` | `dimorphite_dl.neutralize.NeutralizationReaction` | دالة |
| `ديمورفيت_دل_نيوتراليز_نيوتراليزاتيون_ريكتيون_ابلي` | `dimorphite_dl.neutralize.NeutralizationReaction.apply` | دالة |
| `ديمورفيت_دل_نيوتراليز_نيوتراليزاتيون_ريكتيون_مطابقات` | `dimorphite_dl.neutralize.NeutralizationReaction.matches` | دالة |
| `ديمورفيت_دل_ينابل_تسجيل` | `dimorphite_dl.enable_logging` | دالة |
| `ديمورفيت_دل_يو_بروسيس_سميليس_ملف` | `dimorphite_dl.io.process_smiles_file` | دالة |
| `ديمورفيت_دل_يو_تدفق_سميليس` | `dimorphite_dl.io.stream_smiles` | دالة |
| `ديمورفيت_دل_يو_سميليس_بروسيسور` | `dimorphite_dl.io.SMILESProcessor` | دالة |
| `ديمورفيت_دل_يو_سميليس_بروسيسور_تدفق` | `dimorphite_dl.io.SMILESProcessor.stream` | دالة |
| `ديمورفيت_دل_يو_سميليس_بروسيسور_تدفق_باتشيس` | `dimorphite_dl.io.SMILESProcessor.stream_batches` | دالة |
| `ديمورفيت_دل_يو_سميليس_بروسيسور_جلب_إحصاءات` | `dimorphite_dl.io.SMILESProcessor.get_stats` | دالة |
| `ديمورفيت_دل_يو_سميليس_تدفق_خطأ` | `dimorphite_dl.io.SMILESStreamError` | دالة |
| `ديمورفيت_دل_يو_سميليس_ريكورد` | `dimorphite_dl.io.SMILESRecord` | دالة |
| `ديمورفيت_دل_يو_سميليس_فاليداتيون_خطأ` | `dimorphite_dl.io.SMILESValidationError` | دالة |
| `ديمورفيت_دل_LOG_فورمات` | `dimorphite_dl.LOG_FORMAT` | ثابت |
| `ديمورفيت_دل_نيوتراليز_نيوتراليز_باسيس_PER_ATOM` | `dimorphite_dl.neutralize.NEUTRALIZE_PASSES_PER_ATOM` | ثابت |

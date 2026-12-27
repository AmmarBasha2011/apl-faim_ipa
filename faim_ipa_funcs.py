"""مولّد تلقائياً — مكتبة faim_ipa لـ APL.

مكتبة faim_ipa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية faim_ipa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAIM_IPA_FUNCS = {
    "مكتبة_اليجنمينت_اليجنمينت_جريد_اليجنمينت": "faim_ipa.alignment.alignment.GridAlignment",
    "مكتبة_اليجنمينت_اليجنمينت_ستاج_اليجنمينت": "faim_ipa.alignment.alignment.StageAlignment",
    "مكتبة_اليجنمينت_اليجنمينت_مجرد_اليجنمينت": "faim_ipa.alignment.alignment.AbstractAlignment",
    "مكتبة_اليجنمينت_اليجنمينت_مجرد_اليجنمينت_جلب_تيليس": "faim_ipa.alignment.alignment.AbstractAlignment.get_tiles",
    "مكتبة_بيكسي_ذاكرة_مؤقتة_ستاتوس_أدنى_ذاكرة_مؤقتة_حجم_جب": "faim_ipa.pixi.cache_status.min_cache_size_gb",
    "مكتبة_بيكسي_سجل_كوميت_سجل_كوميت": "faim_ipa.pixi.log_commit.log_commit",
    "مكتبة_بيكسي_سرك_ستاتوس_جيت_ستاتوس_كلين": "faim_ipa.pixi.src_status.git_status_clean",
    "مكتبة_داسك_وتيلس_متوسط_كاست_إلى": "faim_ipa.dask_utils.mean_cast_to",
    "مكتبة_ديتيكتيون_بلوبس_ديتيكت_بلوبس": "faim_ipa.detection.blobs.detect_blobs",
    "مكتبة_ديتيكتيون_سبوتس_ديتيكت_سبوتس": "faim_ipa.detection.spots.detect_spots",
    "مكتبة_ديتيكتيون_سبوتس_ديتيكت_سبوتس_2_د": "faim_ipa.detection.spots.detect_spots_2d",
    "مكتبة_ديتيكتيون_وتيلس_كومبوت_اكسيال_سيجما": "faim_ipa.detection.utils.compute_axial_sigma",
    "مكتبة_ديتيكتيون_وتيلس_كومبوت_لاتيرال_سيجما": "faim_ipa.detection.utils.compute_lateral_sigma",
    "مكتبة_ديتيكتيون_وتيلس_يستيمات_سجل_ريسكال_عامل": "faim_ipa.detection.utils.estimate_log_rescale_factor",
    "مكتبة_زار_وتيلس_اكتب_لابيلس_إلى_جمّع": "faim_ipa.zarr_utils.write_labels_to_group",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D": "faim_ipa.stitching.bounding_box.BoundingBox5D",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D_فروم_بوس_اند_شاب": "faim_ipa.stitching.bounding_box.BoundingBox5D.from_pos_and_shape",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D_وفيرلابس": "faim_ipa.stitching.bounding_box.BoundingBox5D.overlaps",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D_وفيرلابس_ين_تشانيل": "faim_ipa.stitching.bounding_box.BoundingBox5D.overlaps_in_channel",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D_وفيرلابس_ين_ز": "faim_ipa.stitching.bounding_box.BoundingBox5D.overlaps_in_z",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D_وفيرلابس_ين_كس": "faim_ipa.stitching.bounding_box.BoundingBox5D.overlaps_in_x",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D_وفيرلابس_ين_وقت": "faim_ipa.stitching.bounding_box.BoundingBox5D.overlaps_in_time",
    "مكتبة_ستيتشينج_باوندينج_بوكس_باوندينج_بوكس_5_D_وفيرلابس_ين_ي": "faim_ipa.stitching.bounding_box.BoundingBox5D.overlaps_in_y",
    "مكتبة_ستيتشينج_تيل_تيل": "faim_ipa.stitching.tile.Tile",
    "مكتبة_ستيتشينج_تيل_تيل_بوسيتيون": "faim_ipa.stitching.tile.TilePosition",
    "مكتبة_ستيتشينج_تيل_تيل_جلب_بوسيتيون": "faim_ipa.stitching.tile.Tile.get_position",
    "مكتبة_ستيتشينج_تيل_تيل_جلب_زيكس_بوسيتيون": "faim_ipa.stitching.tile.Tile.get_zyx_position",
    "مكتبة_ستيتشينج_تيل_تيل_جلب_يكس_بوسيتيون": "faim_ipa.stitching.tile.Tile.get_yx_position",
    "مكتبة_ستيتشينج_تيل_تيل_حمّل_بيانات": "faim_ipa.stitching.tile.Tile.load_data",
    "مكتبة_ستيتشينج_تيل_تيل_حمّل_بيانات_ماسك": "faim_ipa.stitching.tile.Tile.load_data_mask",
    "مكتبة_ستيتشينج_داسك_داسك_تيل_ستيتشير": "faim_ipa.stitching.dask.DaskTileStitcher",
    "مكتبة_ستيتشينج_داسك_داسك_تيل_ستيتشير_جلب_ستيتشيد_داسك_اري": "faim_ipa.stitching.dask.DaskTileStitcher.get_stitched_dask_array",
    "مكتبة_ستيتشينج_داسك_داسك_تيل_ستيتشير_جلب_ستيتشيد_يماج": "faim_ipa.stitching.dask.DaskTileStitcher.get_stitched_image",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_اسيمبل_مقطع": "faim_ipa.stitching.stitching_utils.assemble_chunk",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_ترانسلات_تيليس_2_د": "faim_ipa.stitching.stitching_utils.translate_tiles_2d",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_جلب_ديستانك_ماسك": "faim_ipa.stitching.stitching_utils.get_distance_mask",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_شيفت_إلى_وريجين": "faim_ipa.stitching.stitching_utils.shift_to_origin",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_شيفت_يكس": "faim_ipa.stitching.stitching_utils.shift_yx",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_فوس_لينير": "faim_ipa.stitching.stitching_utils.fuse_linear",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_فوس_لينير_عشوائي": "faim_ipa.stitching.stitching_utils.fuse_linear_random",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_فوس_متوسط": "faim_ipa.stitching.stitching_utils.fuse_mean",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_فوس_مجموع": "faim_ipa.stitching.stitching_utils.fuse_sum",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_فوس_وفيرلي_بود": "faim_ipa.stitching.stitching_utils.fuse_overlay_bwd",
    "مكتبة_ستيتشينج_ستيتشينج_وتيلس_فوس_وفيرلي_فود": "faim_ipa.stitching.stitching_utils.fuse_overlay_fwd",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_OME": "faim_ipa.visiview.acquisition.RegionAcquisitionOME",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_OME_جلب_اكسيس": "faim_ipa.visiview.acquisition.RegionAcquisitionOME.get_axes",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_OME_جلب_تشانيلس": "faim_ipa.visiview.acquisition.RegionAcquisitionOME.get_channels",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_OME_جلب_ز_سباسينج": "faim_ipa.visiview.acquisition.RegionAcquisitionOME.get_z_spacing",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_OME_جلب_يكس_سباسينج": "faim_ipa.visiview.acquisition.RegionAcquisitionOME.get_yx_spacing",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_STK": "faim_ipa.visiview.acquisition.RegionAcquisitionSTK",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_STK_جلب_اكسيس": "faim_ipa.visiview.acquisition.RegionAcquisitionSTK.get_axes",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_STK_جلب_ز_سباسينج": "faim_ipa.visiview.acquisition.RegionAcquisitionSTK.get_z_spacing",
    "مكتبة_فيسيفيو_اكويسيتيون_ريجيون_اكويسيتيون_STK_جلب_يكس_سباسينج": "faim_ipa.visiview.acquisition.RegionAcquisitionSTK.get_yx_spacing",
    "مكتبة_فيسيفيو_اكويسيتيون_ستاكيد_تيل": "faim_ipa.visiview.acquisition.StackedTile",
    "مكتبة_فيسيفيو_اكويسيتيون_ستاكيد_تيل_حمّل_بيانات": "faim_ipa.visiview.acquisition.StackedTile.load_data",
    "مكتبة_فيسيفيو_اكويسيتيون_ستاكيد_تيل_حمّل_بيانات_ماسك": "faim_ipa.visiview.acquisition.StackedTile.load_data_mask",
    "مكتبة_فيسيفيو_وم_كومبانيون_وتيلس_بارس_باسيك_ميتاداتا": "faim_ipa.visiview.ome_companion_utils.parse_basic_metadata",
    "مكتبة_فيسيفيو_وم_كومبانيون_وتيلس_جلب_تشانيلس": "faim_ipa.visiview.ome_companion_utils.get_channels",
    "مكتبة_فيسيفيو_وم_كومبانيون_وتيلس_جلب_ز_سباسينج": "faim_ipa.visiview.ome_companion_utils.get_z_spacing",
    "مكتبة_فيسيفيو_وم_كومبانيون_وتيلس_جلب_ستاج_بوسيتيونس": "faim_ipa.visiview.ome_companion_utils.get_stage_positions",
    "مكتبة_فيسيفيو_وم_كومبانيون_وتيلس_جلب_يكس_سباسينج": "faim_ipa.visiview.ome_companion_utils.get_yx_spacing",
    "مكتبة_فيسيفيو_وم_كومبانيون_وتيلس_جلب_يكسبوسور_وقت": "faim_ipa.visiview.ome_companion_utils.get_exposure_time",
    "مكتبة_ميتاسيريس_وتيلس_داسك_فوس_ريف": "faim_ipa.metaseries_utils_dask.fuse_rev",
    "مكتبة_ميتاسيريس_وتيلس_داسك_فوس_عشوائي_جرادينت": "faim_ipa.metaseries_utils_dask.fuse_random_gradient",
    "مكتبة_ميتاسيريس_وتيلس_داسك_فوس_فو": "faim_ipa.metaseries_utils_dask.fuse_fw",
    "مكتبة_هكس_اكويسيتيون_بلات_اكويسيتيون": "faim_ipa.hcs.acquisition.PlateAcquisition",
    "مكتبة_هكس_اكويسيتيون_بلات_اكويسيتيون_جلب_تشانيل_ميتاداتا": "faim_ipa.hcs.acquisition.PlateAcquisition.get_channel_metadata",
    "مكتبة_هكس_اكويسيتيون_بلات_اكويسيتيون_جلب_كومون_ويل_شاب": "faim_ipa.hcs.acquisition.PlateAcquisition.get_common_well_shape",
    "مكتبة_هكس_اكويسيتيون_بلات_اكويسيتيون_جلب_وميرو_تشانيل_ميتاداتا": "faim_ipa.hcs.acquisition.PlateAcquisition.get_omero_channel_metadata",
    "مكتبة_هكس_اكويسيتيون_بلات_اكويسيتيون_جلب_ويل_اكويسيتيونس": "faim_ipa.hcs.acquisition.PlateAcquisition.get_well_acquisitions",
    "مكتبة_هكس_اكويسيتيون_بلات_اكويسيتيون_جلب_ويل_ناميس": "faim_ipa.hcs.acquisition.PlateAcquisition.get_well_names",
    "مكتبة_هكس_اكويسيتيون_تيل_اليجنمينت_خيارات": "faim_ipa.hcs.acquisition.TileAlignmentOptions",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون": "faim_ipa.hcs.acquisition.WellAcquisition",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_اكسيس": "faim_ipa.hcs.acquisition.WellAcquisition.get_axes",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_تيليس": "faim_ipa.hcs.acquisition.WellAcquisition.get_tiles",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_دتيب": "faim_ipa.hcs.acquisition.WellAcquisition.get_dtype",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_رو_كول": "faim_ipa.hcs.acquisition.WellAcquisition.get_row_col",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_ز_سباسينج": "faim_ipa.hcs.acquisition.WellAcquisition.get_z_spacing",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_شاب": "faim_ipa.hcs.acquisition.WellAcquisition.get_shape",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_كوردينات_ترانسفورماتيونس": "faim_ipa.hcs.acquisition.WellAcquisition.get_coordinate_transformations",
    "مكتبة_هكس_اكويسيتيون_ويل_اكويسيتيون_جلب_يكس_سباسينج": "faim_ipa.hcs.acquisition.WellAcquisition.get_yx_spacing",
    "مكتبة_هكس_بلات_بلات_لياوت": "faim_ipa.hcs.plate.PlateLayout",
    "مكتبة_هكس_بلات_جلب_روس_اند_كولومنس": "faim_ipa.hcs.plate.get_rows_and_columns",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_Z_ادجوستيد_ستاك_اكويسيتيون": "faim_ipa.hcs.cellvoyager.acquisition.ZAdjustedStackAcquisition",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_Z_ادجوستيد_ستاك_اكويسيتيون_إنشاء_ز_مابينج": "faim_ipa.hcs.cellvoyager.acquisition.ZAdjustedStackAcquisition.create_z_mapping",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_ستاك_اكويسيتيون": "faim_ipa.hcs.cellvoyager.acquisition.StackAcquisition",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_ستاك_اكويسيتيون_جلب_تشانيل_ميتاداتا": "faim_ipa.hcs.cellvoyager.acquisition.StackAcquisition.get_channel_metadata",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_ستاك_اكويسيتيون_جلب_ز_سباسينج": "faim_ipa.hcs.cellvoyager.acquisition.StackAcquisition.get_z_spacing",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_سيل_فوياجير_ويل_اكويسيتيون": "faim_ipa.hcs.cellvoyager.acquisition.CellVoyagerWellAcquisition",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_سيل_فوياجير_ويل_اكويسيتيون_جلب_اكسيس": "faim_ipa.hcs.cellvoyager.acquisition.CellVoyagerWellAcquisition.get_axes",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_سيل_فوياجير_ويل_اكويسيتيون_جلب_ز_سباسينج": "faim_ipa.hcs.cellvoyager.acquisition.CellVoyagerWellAcquisition.get_z_spacing",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_سيل_فوياجير_ويل_اكويسيتيون_جلب_يكس_سباسينج": "faim_ipa.hcs.cellvoyager.acquisition.CellVoyagerWellAcquisition.get_yx_spacing",
    "مكتبة_هكس_سيلفوياجير_تيل_ستاكيد_تيل": "faim_ipa.hcs.cellvoyager.tile.StackedTile",
    "مكتبة_هكس_سيلفوياجير_تيل_ستاكيد_تيل_حمّل_بيانات": "faim_ipa.hcs.cellvoyager.tile.StackedTile.load_data",
    "مكتبة_هكس_سيلفوياجير_تيل_ستاكيد_تيل_حمّل_بيانات_ماسك": "faim_ipa.hcs.cellvoyager.tile.StackedTile.load_data_mask",
    "مكتبة_هكس_كونفيرتير_NGFF_بلات": "faim_ipa.hcs.converter.NGFFPlate",
    "مكتبة_هكس_كونفيرتير_كونفيرت_إلى_NGFF_بلات": "faim_ipa.hcs.converter.ConvertToNGFFPlate",
    "مكتبة_هكس_كونفيرتير_كونفيرت_إلى_NGFF_بلات_إنشاء_زار_بلات": "faim_ipa.hcs.converter.ConvertToNGFFPlate.create_zarr_plate",
    "مكتبة_هكس_كونفيرتير_كونفيرت_إلى_NGFF_بلات_شغّل": "faim_ipa.hcs.converter.ConvertToNGFFPlate.run",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_ستاك_اكويسيتيون": "faim_ipa.hcs.imagexpress.acquisition.StackAcquisition",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_سينجل_بلان_اكويسيتيون": "faim_ipa.hcs.imagexpress.acquisition.SinglePlaneAcquisition",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_ميكسيد_اكويسيتيون": "faim_ipa.hcs.imagexpress.acquisition.MixedAcquisition",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_يماج_كسبريس_بلات_اكويسيتيون": "faim_ipa.hcs.imagexpress.acquisition.ImageXpressPlateAcquisition",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_يماج_كسبريس_بلات_اكويسيتيون_جلب_تشانيل_ميتاداتا": "faim_ipa.hcs.imagexpress.acquisition.ImageXpressPlateAcquisition.get_channel_metadata",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_يماج_كسبريس_ويل_اكويسيتيون": "faim_ipa.hcs.imagexpress.acquisition.ImageXpressWellAcquisition",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_يماج_كسبريس_ويل_اكويسيتيون_جلب_اكسيس": "faim_ipa.hcs.imagexpress.acquisition.ImageXpressWellAcquisition.get_axes",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_يماج_كسبريس_ويل_اكويسيتيون_جلب_ز_سباسينج": "faim_ipa.hcs.imagexpress.acquisition.ImageXpressWellAcquisition.get_z_spacing",
    "مكتبة_هكس_يماجيكسبريس_اكويسيتيون_يماج_كسبريس_ويل_اكويسيتيون_جلب_يكس_سباسينج": "faim_ipa.hcs.imagexpress.acquisition.ImageXpressWellAcquisition.get_yx_spacing",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام": "faim_ipa.histogram.UIntHistogram",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_أدنى": "faim_ipa.histogram.UIntHistogram.min",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_أقصى": "faim_ipa.histogram.UIntHistogram.max",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_بلوت": "faim_ipa.histogram.UIntHistogram.plot",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_حدّث": "faim_ipa.histogram.UIntHistogram.update",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_حمّل": "faim_ipa.histogram.UIntHistogram.load",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_ساف": "faim_ipa.histogram.UIntHistogram.save",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_ستد": "faim_ipa.histogram.UIntHistogram.std",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_كوانتيل": "faim_ipa.histogram.UIntHistogram.quantile",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_كومبين": "faim_ipa.histogram.UIntHistogram.combine",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_متوسط": "faim_ipa.histogram.UIntHistogram.mean",
    "مكتبة_هيستوجرام_U_صحيح_هيستوجرام_ن_بينس": "faim_ipa.histogram.UIntHistogram.n_bins",
    "مكتبة_وتيلس_IPA_إعداد": "faim_ipa.utils.IPAConfig",
    "مكتبة_وتيلس_IPA_إعداد_إعداد_اسم": "faim_ipa.utils.IPAConfig.config_name",
    "مكتبة_وتيلس_IPA_إعداد_جيت_ريلاتيف_مسار_إلى_ابسولوت": "faim_ipa.utils.IPAConfig.git_relative_path_to_absolute",
    "مكتبة_وتيلس_IPA_إعداد_حمّل": "faim_ipa.utils.IPAConfig.load",
    "مكتبة_وتيلس_IPA_إعداد_ريفيرينك_دير": "faim_ipa.utils.IPAConfig.reference_dir",
    "مكتبة_وتيلس_IPA_إعداد_ساف": "faim_ipa.utils.IPAConfig.save",
    "مكتبة_وتيلس_IPA_إعداد_مسار_ريلاتيف_إلى_جيت": "faim_ipa.utils.IPAConfig.path_relative_to_git",
    "مكتبة_وتيلس_إنشاء_لوجير": "faim_ipa.utils.create_logger",
    "مكتبة_وتيلس_برومبت_ويث_كويستيوناري": "faim_ipa.utils.prompt_with_questionary",
    "مكتبة_وتيلس_جلب_جيت_روت": "faim_ipa.utils.get_git_root",
    "مكتبة_وتيلس_رجب_إلى_هيكس": "faim_ipa.utils.rgb_to_hex",
    "مكتبة_وتيلس_ريسولف": "faim_ipa.utils.resolve",
    "مكتبة_وتيلس_كويستيوناري_بيدانتيك_فاليداتور": "faim_ipa.utils.QuestionaryPydanticValidator",
    "مكتبة_وتيلس_كويستيوناري_بيدانتيك_فاليداتور_فاليدات": "faim_ipa.utils.QuestionaryPydanticValidator.validate",
    "مكتبة_وتيلس_ماك_ريلاتيف": "faim_ipa.utils.make_relative",
    "مكتبة_وتيلس_مسار_فاليداتور": "faim_ipa.utils.PathValidator",
    "مكتبة_وتيلس_وافيلينجث_إلى_رجب": "faim_ipa.utils.wavelength_to_rgb",
    "مكتبة_يكم_بريبروسيسينج_سيلفوياجير_إنشاء_تابل": "faim_ipa.eicm.preprocessing.cellvoyager.create_table",
    "مكتبة_يكم_بريبروسيسينج_سيلفوياجير_بارس_فيلينام": "faim_ipa.eicm.preprocessing.cellvoyager.parse_filename",
    "مكتبة_يكم_بريبروسيسينج_سيلفوياجير_بويلد_فيلد_ستاكس_فور_تشانيلس": "faim_ipa.eicm.preprocessing.cellvoyager.build_field_stacks_for_channels",
    "مكتبة_يكم_بريبروسيسينج_سيلفوياجير_جلب_اوتبوت_اسم": "faim_ipa.eicm.preprocessing.cellvoyager.get_output_name",
    "مكتبة_يكم_بريبروسيسينج_سيلفوياجير_جلب_ميتاداتا": "faim_ipa.eicm.preprocessing.cellvoyager.get_metadata",
    "مكتبة_يكم_بريبروسيسينج_سيلفوياجير_سوبتراكت_دارك_يماجيس": "faim_ipa.eicm.preprocessing.cellvoyager.subtract_dark_images",
    "مكتبة_يكم_بريبروسيسينج_سيلفوياجير_كومبوت_وسيط_بروجيكتيون": "faim_ipa.eicm.preprocessing.cellvoyager.compute_median_projection",
    "مكتبة_يكم_بريبروسيسينج_مولتيبل_تيليس_متوسط_من_ثريشولديد_ميبس": "faim_ipa.eicm.preprocessing.multiple_tiles.average_of_thresholded_mips",
    "مكتبة_يكم_بريبروسيسينج_مولتيبل_تيليس_متوسط_من_ميبس": "faim_ipa.eicm.preprocessing.multiple_tiles.average_of_mips",
    "مكتبة_يكم_يستيماتور_جاوسيان_2_D_فيت_جلب_كوردس": "faim_ipa.eicm.estimator.gaussian2D_fit.get_coords",
    "مكتبة_يكم_يستيماتور_جاوسيان_2_D_فيت_جلب_كوف_ماتريكس": "faim_ipa.eicm.estimator.gaussian2D_fit.get_cov_matrix",
    "مكتبة_يكم_يستيماتور_جاوسيان_2_D_فيت_جلب_يستيماتيس": "faim_ipa.eicm.estimator.gaussian2D_fit.get_estimates",
    "مكتبة_يكم_يستيماتور_جاوسيان_2_D_فيت_فيت_جاوسيان_2_د": "faim_ipa.eicm.estimator.gaussian2D_fit.fit_gaussian_2d",
    "مكتبة_يكم_يستيماتور_جاوسيان_2_D_فيت_كومبوت_فيتيد_ماتريكس": "faim_ipa.eicm.estimator.gaussian2D_fit.compute_fitted_matrix",
    "مكتبة_يكم_يستيماتور_جاوسيان_2_D_فيت_يليبسويد_2D": "faim_ipa.eicm.estimator.gaussian2D_fit.ellipsoid_2D",
    "مكتبة_يكم_يستيماتور_جاوسيان_بلور_إنشاء_بلوريد_يلوميناتيون_ماتريكس": "faim_ipa.eicm.estimator.gaussian_blur.create_blurred_illumination_matrix",
    "مكتبة_يكم_يستيماتور_كثير_حدود_فيت_كثير_حدود_فيت": "faim_ipa.eicm.estimator.polynomial_fit.polynomial_fit",
    "مكتبة_يكم_يستيماتور_وتيلس_نورماليز_ماتريكس": "faim_ipa.eicm.estimator.utils.normalize_matrix",
    "مكتبة_يو_ميتاداتا_تشانيل_ميتاداتا": "faim_ipa.io.metadata.ChannelMetadata",
    "مكتبة_يو_ميتاسيريس_حمّل_ميتاسيريس_تيف": "faim_ipa.io.metaseries.load_metaseries_tiff",
    "مكتبة_يو_ميتاسيريس_حمّل_ميتاسيريس_تيف_ميتاداتا": "faim_ipa.io.metaseries.load_metaseries_tiff_metadata",
}

FAIM_IPA_CONSTS = {
    "مكتبة_بيكسي_ذاكرة_مؤقتة_ستاتوس_GB": "faim_ipa.pixi.cache_status.GB",
    "مكتبة_فيسيفيو_وم_كومبانيون_وتيلس_ستشيما": "faim_ipa.visiview.ome_companion_utils.SCHEMA",
    "مكتبة_هكس_بلات_بلات_لياوت_I18": "faim_ipa.hcs.plate.PlateLayout.I18",
    "مكتبة_هكس_بلات_بلات_لياوت_I24": "faim_ipa.hcs.plate.PlateLayout.I24",
    "مكتبة_هكس_بلات_بلات_لياوت_I384": "faim_ipa.hcs.plate.PlateLayout.I384",
    "مكتبة_هكس_بلات_بلات_لياوت_I96": "faim_ipa.hcs.plate.PlateLayout.I96",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_BTS_NS": "faim_ipa.hcs.cellvoyager.acquisition.BTS_NS",
    "مكتبة_هكس_سيلفوياجير_اكويسيتيون_TYPE_تشيكينج": "faim_ipa.hcs.cellvoyager.acquisition.TYPE_CHECKING",
    "مكتبة_هكس_كونفيرتير_TYPE_تشيكينج": "faim_ipa.hcs.converter.TYPE_CHECKING",
}

IMPORT_MODULES = ['faim_ipa', 'faim_ipa.alignment.alignment', 'faim_ipa.dask_utils', 'faim_ipa.detection.blobs', 'faim_ipa.detection.spots', 'faim_ipa.detection.utils', 'faim_ipa.eicm.estimator.gaussian2D_fit', 'faim_ipa.eicm.estimator.gaussian_blur', 'faim_ipa.eicm.estimator.polynomial_fit', 'faim_ipa.eicm.estimator.utils', 'faim_ipa.eicm.preprocessing.cellvoyager', 'faim_ipa.eicm.preprocessing.multiple_tiles', 'faim_ipa.hcs.acquisition', 'faim_ipa.hcs.cellvoyager.acquisition', 'faim_ipa.hcs.cellvoyager.tile', 'faim_ipa.hcs.converter', 'faim_ipa.hcs.imagexpress.acquisition', 'faim_ipa.hcs.plate', 'faim_ipa.histogram', 'faim_ipa.io.metadata', 'faim_ipa.io.metaseries', 'faim_ipa.metaseries_utils_dask', 'faim_ipa.pixi.cache_status', 'faim_ipa.pixi.log_commit', 'faim_ipa.pixi.src_status', 'faim_ipa.stitching.bounding_box', 'faim_ipa.stitching.dask', 'faim_ipa.stitching.stitching_utils', 'faim_ipa.stitching.tile', 'faim_ipa.utils', 'faim_ipa.visiview.acquisition', 'faim_ipa.visiview.ome_companion_utils', 'faim_ipa.zarr_utils']
IMPORT_CHECK = r"(?<![\w.])(?:faim_ipa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAIM_IPA_HELP = [
    "# faim_ipa - مكتبة faim_ipa للغة APL",
]

_FAIM_IPA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _faim_ipa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAIM_IPA_CONSTS:
        return FAIM_IPA_CONSTS[word]
    if word in FAIM_IPA_FUNCS:
        return FAIM_IPA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAIM_IPA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAIM_IPA_TOKEN.sub(_faim_ipa_replace, text)

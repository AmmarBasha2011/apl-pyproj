"""مولّد تلقائياً — مكتبة pyproj لـ APL.

الإسقاطات الجغرافية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyproj، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPROJ_FUNCS = {
    "باي_بروج_اوي_B_بوكس": "pyproj.aoi.BBox",
    "باي_بروج_اوي_B_بوكس_يحتوي": "pyproj.aoi.BBox.contains",
    "باي_بروج_اوي_B_بوكس_ينتيرسيكتس": "pyproj.aoi.BBox.intersects",
    "باي_بروج_اوي_اري_من_وس": "pyproj.aoi.AreaOfUse",
    "باي_بروج_اوي_اري_من_ينتيريست": "pyproj.aoi.AreaOfInterest",
    "باي_بروج_بروج_بروج": "pyproj.proj.Proj",
    "باي_بروج_بروج_بروج_إلى_لاتلونج": "pyproj.proj.Proj.to_latlong",
    "باي_بروج_بروج_بروج_إلى_لاتلونج_ديف": "pyproj.proj.Proj.to_latlong_def",
    "باي_بروج_بروج_بروج_جلب_فاكتورس": "pyproj.proj.Proj.get_factors",
    "باي_بروج_بروج_بروج_ديفينيتيون_نص": "pyproj.proj.Proj.definition_string",
    "باي_بروج_ترانسفورمير_ترانسفورم": "pyproj.transformer.transform",
    "باي_بروج_ترانسفورمير_ترانسفورمير": "pyproj.transformer.Transformer",
    "باي_بروج_ترانسفورمير_ترانسفورمير_إلى_بروج_4": "pyproj.transformer.Transformer.to_proj4",
    "باي_بروج_ترانسفورمير_ترانسفورمير_إلى_جسون": "pyproj.transformer.Transformer.to_json",
    "باي_بروج_ترانسفورمير_ترانسفورمير_إلى_جسون_قاموس": "pyproj.transformer.Transformer.to_json_dict",
    "باي_بروج_ترانسفورمير_ترانسفورمير_إلى_وكت": "pyproj.transformer.Transformer.to_wkt",
    "باي_بروج_ترانسفورمير_ترانسفورمير_ترانسفورم": "pyproj.transformer.Transformer.transform",
    "باي_بروج_ترانسفورمير_ترانسفورمير_ترانسفورم_باوندس": "pyproj.transformer.Transformer.transform_bounds",
    "باي_بروج_ترانسفورمير_ترانسفورمير_جلب_آخر_وسيد_وبيراتيون": "pyproj.transformer.Transformer.get_last_used_operation",
    "باي_بروج_ترانسفورمير_ترانسفورمير_جمّع": "pyproj.transformer.TransformerGroup",
    "باي_بروج_ترانسفورمير_ترانسفورمير_جمّع_دونلود_جريدس": "pyproj.transformer.TransformerGroup.download_grids",
    "باي_بروج_ترانسفورمير_ترانسفورمير_فروم_CRS": "pyproj.transformer.TransformerFromCRS",
    "باي_بروج_ترانسفورمير_ترانسفورمير_فروم_بروج": "pyproj.transformer.Transformer.from_proj",
    "باي_بروج_ترانسفورمير_ترانسفورمير_فروم_بيبيلين": "pyproj.transformer.Transformer.from_pipeline",
    "باي_بروج_ترانسفورمير_ترانسفورمير_فروم_بيبيلين_2": "pyproj.transformer.TransformerFromPipeline",
    "باي_بروج_ترانسفورمير_ترانسفورمير_فروم_كرس": "pyproj.transformer.Transformer.from_crs",
    "باي_بروج_ترانسفورمير_ترانسفورمير_لوكال": "pyproj.transformer.TransformerLocal",
    "باي_بروج_ترانسفورمير_ترانسفورمير_ماكير": "pyproj.transformer.TransformerMaker",
    "باي_بروج_ترانسفورمير_ترانسفورمير_هل_يكساكت_سام": "pyproj.transformer.Transformer.is_exact_same",
    "باي_بروج_ترانسفورمير_ترانسفورمير_ونساف": "pyproj.transformer.TransformerUnsafe",
    "باي_بروج_ترانسفورمير_ترانسفورمير_يترانسفورم": "pyproj.transformer.Transformer.itransform",
    "باي_بروج_ترانسفورمير_يترانسفورم": "pyproj.transformer.itransform",
    "باي_بروج_تزامن_جلب_ترانسفورم_جريد_قائمة": "pyproj.sync.get_transform_grid_list",
    "باي_بروج_جيود_اعكس_ازيموث": "pyproj.geod.reverse_azimuth",
    "باي_بروج_جيود_جيود": "pyproj.geod.Geod",
    "باي_بروج_جيود_جيود_بوليجون_اري_بيريميتير": "pyproj.geod.Geod.polygon_area_perimeter",
    "باي_بروج_جيود_جيود_جيوميتري_اري_بيريميتير": "pyproj.geod.Geod.geometry_area_perimeter",
    "باي_بروج_جيود_جيود_جيوميتري_طول": "pyproj.geod.Geod.geometry_length",
    "باي_بروج_جيود_جيود_سطر_طول": "pyproj.geod.Geod.line_length",
    "باي_بروج_جيود_جيود_سطر_لينجثس": "pyproj.geod.Geod.line_lengths",
    "باي_بروج_جيود_جيود_فود": "pyproj.geod.Geod.fwd",
    "باي_بروج_جيود_جيود_فود_ينتيرميديات": "pyproj.geod.Geod.fwd_intermediate",
    "باي_بروج_جيود_جيود_نبتس": "pyproj.geod.Geod.npts",
    "باي_بروج_جيود_جيود_ينف": "pyproj.geod.Geod.inv",
    "باي_بروج_جيود_جيود_ينف_ينتيرميديات": "pyproj.geod.Geod.inv_intermediate",
    "باي_بروج_داتادير_ألحق_بيانات_دير": "pyproj.datadir.append_data_dir",
    "باي_بروج_داتادير_جلب_بيانات_دير": "pyproj.datadir.get_data_dir",
    "باي_بروج_داتادير_ضبط_بيانات_دير": "pyproj.datadir.set_data_dir",
    "باي_بروج_كرس_داتوم_كوستوم_بريم_ميريديان": "pyproj.crs.datum.CustomPrimeMeridian",
    "باي_بروج_كرس_داتوم_كوستوم_داتوم": "pyproj.crs.datum.CustomDatum",
    "باي_بروج_كرس_داتوم_كوستوم_يليبسويد": "pyproj.crs.datum.CustomEllipsoid",
    "باي_بروج_كرس_كرس_CRS": "pyproj.crs.crs.CRS",
    "باي_بروج_كرس_كرس_CRS_إلى_2_د": "pyproj.crs.crs.CRS.to_2d",
    "باي_بروج_كرس_كرس_CRS_إلى_3_د": "pyproj.crs.crs.CRS.to_3d",
    "باي_بروج_كرس_كرس_CRS_إلى_اوثوريتي": "pyproj.crs.crs.CRS.to_authority",
    "باي_بروج_كرس_كرس_CRS_إلى_بروج_4": "pyproj.crs.crs.CRS.to_proj4",
    "باي_بروج_كرس_كرس_CRS_إلى_جسون": "pyproj.crs.crs.CRS.to_json",
    "باي_بروج_كرس_كرس_CRS_إلى_جسون_قاموس": "pyproj.crs.crs.CRS.to_json_dict",
    "باي_بروج_كرس_كرس_CRS_إلى_قاموس": "pyproj.crs.crs.CRS.to_dict",
    "باي_بروج_كرس_كرس_CRS_إلى_كف": "pyproj.crs.crs.CRS.to_cf",
    "باي_بروج_كرس_كرس_CRS_إلى_نص": "pyproj.crs.crs.CRS.to_string",
    "باي_بروج_كرس_كرس_CRS_إلى_وكت": "pyproj.crs.crs.CRS.to_wkt",
    "باي_بروج_كرس_كرس_CRS_إلى_يبسج": "pyproj.crs.crs.CRS.to_epsg",
    "باي_بروج_كرس_كرس_CRS_جلب_جيود": "pyproj.crs.crs.CRS.get_geod",
    "باي_بروج_كرس_كرس_CRS_جلب_نون_ديبريكاتيد": "pyproj.crs.crs.CRS.get_non_deprecated",
    "باي_بروج_كرس_كرس_CRS_فروم_اوثوريتي": "pyproj.crs.crs.CRS.from_authority",
    "باي_بروج_كرس_كرس_CRS_فروم_بروج_4": "pyproj.crs.crs.CRS.from_proj4",
    "باي_بروج_كرس_كرس_CRS_فروم_جسون": "pyproj.crs.crs.CRS.from_json",
    "باي_بروج_كرس_كرس_CRS_فروم_جسون_قاموس": "pyproj.crs.crs.CRS.from_json_dict",
    "باي_بروج_كرس_كرس_CRS_فروم_قاموس": "pyproj.crs.crs.CRS.from_dict",
    "باي_بروج_كرس_كرس_CRS_فروم_كف": "pyproj.crs.crs.CRS.from_cf",
    "باي_بروج_كرس_كرس_CRS_فروم_نص": "pyproj.crs.crs.CRS.from_string",
    "باي_بروج_كرس_كرس_CRS_فروم_وسير_ينبوت": "pyproj.crs.crs.CRS.from_user_input",
    "باي_بروج_كرس_كرس_CRS_فروم_وكت": "pyproj.crs.crs.CRS.from_wkt",
    "باي_بروج_كرس_كرس_CRS_فروم_يبسج": "pyproj.crs.crs.CRS.from_epsg",
    "باي_بروج_كرس_كرس_CRS_قائمة_اوثوريتي": "pyproj.crs.crs.CRS.list_authority",
    "باي_بروج_كرس_كرس_CRS_كس_إلى_كف": "pyproj.crs.crs.CRS.cs_to_cf",
    "باي_بروج_كرس_كرس_CRS_لوكال": "pyproj.crs.crs.CRSLocal",
    "باي_بروج_كرس_كرس_CRS_هل_يكساكت_سام": "pyproj.crs.crs.CRS.is_exact_same",
    "باي_بروج_كرس_كرس_CRS_يكوالس": "pyproj.crs.crs.CRS.equals",
    "باي_بروج_كرس_كرس_باوند_CRS": "pyproj.crs.crs.BoundCRS",
    "باي_بروج_كرس_كرس_بروجيكتيد_CRS": "pyproj.crs.crs.ProjectedCRS",
    "باي_بروج_كرس_كرس_جيوجرافيك_CRS": "pyproj.crs.crs.GeographicCRS",
    "باي_بروج_كرس_كرس_جيوسينتريك_CRS": "pyproj.crs.crs.GeocentricCRS",
    "باي_بروج_كرس_كرس_ديريفيد_جيوجرافيك_CRS": "pyproj.crs.crs.DerivedGeographicCRS",
    "باي_بروج_كرس_كرس_فيرتيكال_CRS": "pyproj.crs.crs.VerticalCRS",
    "باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS": "pyproj.crs.crs.CustomConstructorCRS",
    "باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS_إلى_2_د": "pyproj.crs.crs.CustomConstructorCRS.to_2d",
    "باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS_إلى_3_د": "pyproj.crs.crs.CustomConstructorCRS.to_3d",
    "باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS_فروم_وسير_ينبوت": "pyproj.crs.crs.CustomConstructorCRS.from_user_input",
    "باي_بروج_كرس_كرس_كومباوند_CRS": "pyproj.crs.crs.CompoundCRS",
    "باي_بروج_كرس_كوردينات_سيستيم_فيرتيكال_CS": "pyproj.crs.coordinate_system.VerticalCS",
    "باي_بروج_كرس_كوردينات_سيستيم_كارتيسيان_2_DCS": "pyproj.crs.coordinate_system.Cartesian2DCS",
    "باي_بروج_كرس_كوردينات_سيستيم_يليبسويدال_2_DCS": "pyproj.crs.coordinate_system.Ellipsoidal2DCS",
    "باي_بروج_كرس_كوردينات_سيستيم_يليبسويدال_3_DCS": "pyproj.crs.coordinate_system.Ellipsoidal3DCS",
    "باي_بروج_كرس_كوردينات_وبيراتيون_UTM_كونفيرسيون": "pyproj.crs.coordinate_operation.UTMConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_إلى_WGS_84_ترانسفورماتيون": "pyproj.crs.coordinate_operation.ToWGS84Transformation",
    "باي_بروج_كرس_كوردينات_وبيراتيون_ازيموثال_يكويديستانت_كونفيرسيون": "pyproj.crs.coordinate_operation.AzimuthalEquidistantConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_البيرس_يكوال_اري_كونفيرسيون": "pyproj.crs.coordinate_operation.AlbersEqualAreaConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_بول_روتاتيون_نيت_CDFCF_كونفيرسيون": "pyproj.crs.coordinate_operation.PoleRotationNetCDFCFConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_بولار_ستيريوجرافيك_A_كونفيرسيون": "pyproj.crs.coordinate_operation.PolarStereographicAConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_بولار_ستيريوجرافيك_B_كونفيرسيون": "pyproj.crs.coordinate_operation.PolarStereographicBConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_ترانسفيرس_ميركاتور_كونفيرسيون": "pyproj.crs.coordinate_operation.TransverseMercatorConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_جيوستاتيوناري_ساتيليت_كونفيرسيون": "pyproj.crs.coordinate_operation.GeostationarySatelliteConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_روتاتيد_لاتيتود_لونجيتود_كونفيرسيون": "pyproj.crs.coordinate_operation.RotatedLatitudeLongitudeConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_ستيريوجرافيك_كونفيرسيون": "pyproj.crs.coordinate_operation.StereographicConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_سينوسويدال_كونفيرسيون": "pyproj.crs.coordinate_operation.SinusoidalConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_فيرتيكال_بيرسبيكتيف_كونفيرسيون": "pyproj.crs.coordinate_operation.VerticalPerspectiveConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_ازيموثال_يكوال_اري_كونفيرسيون": "pyproj.crs.coordinate_operation.LambertAzimuthalEqualAreaConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_سيليندريكال_يكوال_اري_سكال_كونفيرسيون": "pyproj.crs.coordinate_operation.LambertCylindricalEqualAreaScaleConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_سيليندريكال_يكوال_اري_كونفيرسيون": "pyproj.crs.coordinate_operation.LambertCylindricalEqualAreaConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_كونفورمال_كونيك_1_SP_كونفيرسيون": "pyproj.crs.coordinate_operation.LambertConformalConic1SPConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_كونفورمال_كونيك_2_SP_كونفيرسيون": "pyproj.crs.coordinate_operation.LambertConformalConic2SPConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_ميركاتور_A_كونفيرسيون": "pyproj.crs.coordinate_operation.MercatorAConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_ميركاتور_B_كونفيرسيون": "pyproj.crs.coordinate_operation.MercatorBConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_هوتين_وبليكوي_ميركاتور_B_كونفيرسيون": "pyproj.crs.coordinate_operation.HotineObliqueMercatorBConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_ورثوجرافيك_كونفيرسيون": "pyproj.crs.coordinate_operation.OrthographicConversion",
    "باي_بروج_كرس_كوردينات_وبيراتيون_يكويديستانت_سيليندريكال_كونفيرسيون": "pyproj.crs.coordinate_operation.EquidistantCylindricalConversion",
    "باي_بروج_كرس_ينومس_داتوم_نوع": "pyproj.crs.enums.DatumType",
    "باي_بروج_كرس_ينومس_فيرتيكال_CS_اكسيس": "pyproj.crs.enums.VerticalCSAxis",
    "باي_بروج_كرس_ينومس_كارتيسيان_2_DCS_اكسيس": "pyproj.crs.enums.Cartesian2DCSAxis",
    "باي_بروج_كرس_ينومس_كوردينات_وبيراتيون_نوع": "pyproj.crs.enums.CoordinateOperationType",
    "باي_بروج_كرس_ينومس_يليبسويدال_2_DCS_اكسيس": "pyproj.crs.enums.Ellipsoidal2DCSAxis",
    "باي_بروج_كرس_ينومس_يليبسويدال_3_DCS_اكسيس": "pyproj.crs.enums.Ellipsoidal3DCSAxis",
    "باي_بروج_نيتورك_ضبط_كا_بوندل_مسار": "pyproj.network.set_ca_bundle_path",
    "باي_بروج_وتيلس_بيانات_نوع": "pyproj.utils.DataType",
    "باي_بروج_وتيلس_سترتوبول": "pyproj.utils.strtobool",
    "باي_بروج_وتيلس_نومبي_ينكودير": "pyproj.utils.NumpyEncoder",
    "باي_بروج_وتيلس_نومبي_ينكودير_افتراضي": "pyproj.utils.NumpyEncoder.default",
    "باي_بروج_وتيلس_هل_نول": "pyproj.utils.is_null",
    "باي_بروج_يكسيبتيونس_CRS_خطأ": "pyproj.exceptions.CRSError",
    "باي_بروج_يكسيبتيونس_بروج_خطأ": "pyproj.exceptions.ProjError",
    "باي_بروج_يكسيبتيونس_بيانات_دير_خطأ": "pyproj.exceptions.DataDirError",
    "باي_بروج_يكسيبتيونس_جيود_خطأ": "pyproj.exceptions.GeodError",
    "باي_بروج_ينومس_CRS_يكستينت_وس": "pyproj.enums.CRSExtentUse",
    "باي_بروج_ينومس_PJ_نوع": "pyproj.enums.PJType",
    "باي_بروج_ينومس_أساس_ينوم": "pyproj.enums.BaseEnum",
    "باي_بروج_ينومس_أساس_ينوم_إنشاء": "pyproj.enums.BaseEnum.create",
    "باي_بروج_ينومس_بروج_فيرسيون": "pyproj.enums.ProjVersion",
    "باي_بروج_ينومس_ترانسفورم_ديريكتيون": "pyproj.enums.TransformDirection",
    "باي_بروج_ينومس_جريد_افيلابيليتي_وس": "pyproj.enums.GridAvailabilityUse",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم": "pyproj.enums.GeodIntermediateFlag",
    "باي_بروج_ينومس_وكت_فيرسيون": "pyproj.enums.WktVersion",
    "باي_بروج_ينومس_ينتيرميديات_CRS_وس": "pyproj.enums.IntermediateCRSUse",
}

PYPROJ_CONSTS = {
    "باي_بروج_PROJ_فيرسيون_STR": "pyproj.PROJ_VERSION_STR",
    "باي_بروج_PROJ_كومبيليد_فيرسيون_STR": "pyproj.PROJ_COMPILED_VERSION_STR",
    "باي_بروج_كرس_كوردينات_سيستيم_UNIT_METRE": "pyproj.crs.coordinate_system.UNIT_METRE",
    "باي_بروج_كرس_كوردينات_سيستيم_UNIT_ديجري": "pyproj.crs.coordinate_system.UNIT_DEGREE",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_AZIS_KEEP": "pyproj.enums.GeodIntermediateFlag.AZIS_KEEP",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_AZIS_تجاهل": "pyproj.enums.GeodIntermediateFlag.AZIS_DISCARD",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_DEL_S_NO_ريكالك": "pyproj.enums.GeodIntermediateFlag.DEL_S_NO_RECALC",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_DEL_S_ريكالك": "pyproj.enums.GeodIntermediateFlag.DEL_S_RECALC",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_NPTS_CEIL": "pyproj.enums.GeodIntermediateFlag.NPTS_CEIL",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_NPTS_ROUND": "pyproj.enums.GeodIntermediateFlag.NPTS_ROUND",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_NPTS_TRUNC": "pyproj.enums.GeodIntermediateFlag.NPTS_TRUNC",
    "باي_بروج_ينومس_جيود_ينتيرميديات_علم_افتراضي": "pyproj.enums.GeodIntermediateFlag.DEFAULT",
}

IMPORT_MODULES = ['pyproj', 'pyproj.aoi', 'pyproj.crs.coordinate_operation', 'pyproj.crs.coordinate_system', 'pyproj.crs.crs', 'pyproj.crs.datum', 'pyproj.crs.enums', 'pyproj.datadir', 'pyproj.enums', 'pyproj.exceptions', 'pyproj.geod', 'pyproj.network', 'pyproj.proj', 'pyproj.sync', 'pyproj.transformer', 'pyproj.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyproj)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPROJ_HELP = [
    "# pyproj - الإسقاطات الجغرافية",
]

_PYPROJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyproj_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPROJ_CONSTS:
        return PYPROJ_CONSTS[word]
    if word in PYPROJ_FUNCS:
        return PYPROJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPROJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPROJ_TOKEN.sub(_pyproj_replace, text)

# مكتبة pyproj للغة APL

الإسقاطات الجغرافية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyproj`.

## التثبيت

```
عمار مكتبة تحميل pyproj
```

أو من داخل مشروعك:

```apl
استورد pyproj
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyproj`، فلازم تكون متسطبة:

```
pip install pyproj
```

## الكلمات اللي بتضيفها

**156 عنصراً عربياً** (الدوال: 144، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_بروج_اوي_B_بوكس` | `pyproj.aoi.BBox` | دالة |
| `باي_بروج_اوي_B_بوكس_يحتوي` | `pyproj.aoi.BBox.contains` | دالة |
| `باي_بروج_اوي_B_بوكس_ينتيرسيكتس` | `pyproj.aoi.BBox.intersects` | دالة |
| `باي_بروج_اوي_اري_من_وس` | `pyproj.aoi.AreaOfUse` | دالة |
| `باي_بروج_اوي_اري_من_ينتيريست` | `pyproj.aoi.AreaOfInterest` | دالة |
| `باي_بروج_بروج_بروج` | `pyproj.proj.Proj` | دالة |
| `باي_بروج_بروج_بروج_إلى_لاتلونج` | `pyproj.proj.Proj.to_latlong` | دالة |
| `باي_بروج_بروج_بروج_إلى_لاتلونج_ديف` | `pyproj.proj.Proj.to_latlong_def` | دالة |
| `باي_بروج_بروج_بروج_جلب_فاكتورس` | `pyproj.proj.Proj.get_factors` | دالة |
| `باي_بروج_بروج_بروج_ديفينيتيون_نص` | `pyproj.proj.Proj.definition_string` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورم` | `pyproj.transformer.transform` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير` | `pyproj.transformer.Transformer` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_إلى_بروج_4` | `pyproj.transformer.Transformer.to_proj4` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_إلى_جسون` | `pyproj.transformer.Transformer.to_json` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_إلى_جسون_قاموس` | `pyproj.transformer.Transformer.to_json_dict` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_إلى_وكت` | `pyproj.transformer.Transformer.to_wkt` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_ترانسفورم` | `pyproj.transformer.Transformer.transform` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_ترانسفورم_باوندس` | `pyproj.transformer.Transformer.transform_bounds` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_جلب_آخر_وسيد_وبيراتيون` | `pyproj.transformer.Transformer.get_last_used_operation` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_جمّع` | `pyproj.transformer.TransformerGroup` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_جمّع_دونلود_جريدس` | `pyproj.transformer.TransformerGroup.download_grids` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_فروم_CRS` | `pyproj.transformer.TransformerFromCRS` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_فروم_بروج` | `pyproj.transformer.Transformer.from_proj` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_فروم_بيبيلين` | `pyproj.transformer.Transformer.from_pipeline` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_فروم_بيبيلين_2` | `pyproj.transformer.TransformerFromPipeline` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_فروم_كرس` | `pyproj.transformer.Transformer.from_crs` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_لوكال` | `pyproj.transformer.TransformerLocal` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_ماكير` | `pyproj.transformer.TransformerMaker` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_هل_يكساكت_سام` | `pyproj.transformer.Transformer.is_exact_same` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_ونساف` | `pyproj.transformer.TransformerUnsafe` | دالة |
| `باي_بروج_ترانسفورمير_ترانسفورمير_يترانسفورم` | `pyproj.transformer.Transformer.itransform` | دالة |
| `باي_بروج_ترانسفورمير_يترانسفورم` | `pyproj.transformer.itransform` | دالة |
| `باي_بروج_تزامن_جلب_ترانسفورم_جريد_قائمة` | `pyproj.sync.get_transform_grid_list` | دالة |
| `باي_بروج_جيود_اعكس_ازيموث` | `pyproj.geod.reverse_azimuth` | دالة |
| `باي_بروج_جيود_جيود` | `pyproj.geod.Geod` | دالة |
| `باي_بروج_جيود_جيود_بوليجون_اري_بيريميتير` | `pyproj.geod.Geod.polygon_area_perimeter` | دالة |
| `باي_بروج_جيود_جيود_جيوميتري_اري_بيريميتير` | `pyproj.geod.Geod.geometry_area_perimeter` | دالة |
| `باي_بروج_جيود_جيود_جيوميتري_طول` | `pyproj.geod.Geod.geometry_length` | دالة |
| `باي_بروج_جيود_جيود_سطر_طول` | `pyproj.geod.Geod.line_length` | دالة |
| `باي_بروج_جيود_جيود_سطر_لينجثس` | `pyproj.geod.Geod.line_lengths` | دالة |
| `باي_بروج_جيود_جيود_فود` | `pyproj.geod.Geod.fwd` | دالة |
| `باي_بروج_جيود_جيود_فود_ينتيرميديات` | `pyproj.geod.Geod.fwd_intermediate` | دالة |
| `باي_بروج_جيود_جيود_نبتس` | `pyproj.geod.Geod.npts` | دالة |
| `باي_بروج_جيود_جيود_ينف` | `pyproj.geod.Geod.inv` | دالة |
| `باي_بروج_جيود_جيود_ينف_ينتيرميديات` | `pyproj.geod.Geod.inv_intermediate` | دالة |
| `باي_بروج_داتادير_ألحق_بيانات_دير` | `pyproj.datadir.append_data_dir` | دالة |
| `باي_بروج_داتادير_جلب_بيانات_دير` | `pyproj.datadir.get_data_dir` | دالة |
| `باي_بروج_داتادير_ضبط_بيانات_دير` | `pyproj.datadir.set_data_dir` | دالة |
| `باي_بروج_كرس_داتوم_كوستوم_بريم_ميريديان` | `pyproj.crs.datum.CustomPrimeMeridian` | دالة |
| `باي_بروج_كرس_داتوم_كوستوم_داتوم` | `pyproj.crs.datum.CustomDatum` | دالة |
| `باي_بروج_كرس_داتوم_كوستوم_يليبسويد` | `pyproj.crs.datum.CustomEllipsoid` | دالة |
| `باي_بروج_كرس_كرس_CRS` | `pyproj.crs.crs.CRS` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_2_د` | `pyproj.crs.crs.CRS.to_2d` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_3_د` | `pyproj.crs.crs.CRS.to_3d` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_اوثوريتي` | `pyproj.crs.crs.CRS.to_authority` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_بروج_4` | `pyproj.crs.crs.CRS.to_proj4` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_جسون` | `pyproj.crs.crs.CRS.to_json` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_جسون_قاموس` | `pyproj.crs.crs.CRS.to_json_dict` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_قاموس` | `pyproj.crs.crs.CRS.to_dict` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_كف` | `pyproj.crs.crs.CRS.to_cf` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_نص` | `pyproj.crs.crs.CRS.to_string` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_وكت` | `pyproj.crs.crs.CRS.to_wkt` | دالة |
| `باي_بروج_كرس_كرس_CRS_إلى_يبسج` | `pyproj.crs.crs.CRS.to_epsg` | دالة |
| `باي_بروج_كرس_كرس_CRS_جلب_جيود` | `pyproj.crs.crs.CRS.get_geod` | دالة |
| `باي_بروج_كرس_كرس_CRS_جلب_نون_ديبريكاتيد` | `pyproj.crs.crs.CRS.get_non_deprecated` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_اوثوريتي` | `pyproj.crs.crs.CRS.from_authority` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_بروج_4` | `pyproj.crs.crs.CRS.from_proj4` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_جسون` | `pyproj.crs.crs.CRS.from_json` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_جسون_قاموس` | `pyproj.crs.crs.CRS.from_json_dict` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_قاموس` | `pyproj.crs.crs.CRS.from_dict` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_كف` | `pyproj.crs.crs.CRS.from_cf` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_نص` | `pyproj.crs.crs.CRS.from_string` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_وسير_ينبوت` | `pyproj.crs.crs.CRS.from_user_input` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_وكت` | `pyproj.crs.crs.CRS.from_wkt` | دالة |
| `باي_بروج_كرس_كرس_CRS_فروم_يبسج` | `pyproj.crs.crs.CRS.from_epsg` | دالة |
| `باي_بروج_كرس_كرس_CRS_قائمة_اوثوريتي` | `pyproj.crs.crs.CRS.list_authority` | دالة |
| `باي_بروج_كرس_كرس_CRS_كس_إلى_كف` | `pyproj.crs.crs.CRS.cs_to_cf` | دالة |
| `باي_بروج_كرس_كرس_CRS_لوكال` | `pyproj.crs.crs.CRSLocal` | دالة |
| `باي_بروج_كرس_كرس_CRS_هل_يكساكت_سام` | `pyproj.crs.crs.CRS.is_exact_same` | دالة |
| `باي_بروج_كرس_كرس_CRS_يكوالس` | `pyproj.crs.crs.CRS.equals` | دالة |
| `باي_بروج_كرس_كرس_باوند_CRS` | `pyproj.crs.crs.BoundCRS` | دالة |
| `باي_بروج_كرس_كرس_بروجيكتيد_CRS` | `pyproj.crs.crs.ProjectedCRS` | دالة |
| `باي_بروج_كرس_كرس_جيوجرافيك_CRS` | `pyproj.crs.crs.GeographicCRS` | دالة |
| `باي_بروج_كرس_كرس_جيوسينتريك_CRS` | `pyproj.crs.crs.GeocentricCRS` | دالة |
| `باي_بروج_كرس_كرس_ديريفيد_جيوجرافيك_CRS` | `pyproj.crs.crs.DerivedGeographicCRS` | دالة |
| `باي_بروج_كرس_كرس_فيرتيكال_CRS` | `pyproj.crs.crs.VerticalCRS` | دالة |
| `باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS` | `pyproj.crs.crs.CustomConstructorCRS` | دالة |
| `باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS_إلى_2_د` | `pyproj.crs.crs.CustomConstructorCRS.to_2d` | دالة |
| `باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS_إلى_3_د` | `pyproj.crs.crs.CustomConstructorCRS.to_3d` | دالة |
| `باي_بروج_كرس_كرس_كوستوم_كونستروكتور_CRS_فروم_وسير_ينبوت` | `pyproj.crs.crs.CustomConstructorCRS.from_user_input` | دالة |
| `باي_بروج_كرس_كرس_كومباوند_CRS` | `pyproj.crs.crs.CompoundCRS` | دالة |
| `باي_بروج_كرس_كوردينات_سيستيم_فيرتيكال_CS` | `pyproj.crs.coordinate_system.VerticalCS` | دالة |
| `باي_بروج_كرس_كوردينات_سيستيم_كارتيسيان_2_DCS` | `pyproj.crs.coordinate_system.Cartesian2DCS` | دالة |
| `باي_بروج_كرس_كوردينات_سيستيم_يليبسويدال_2_DCS` | `pyproj.crs.coordinate_system.Ellipsoidal2DCS` | دالة |
| `باي_بروج_كرس_كوردينات_سيستيم_يليبسويدال_3_DCS` | `pyproj.crs.coordinate_system.Ellipsoidal3DCS` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_UTM_كونفيرسيون` | `pyproj.crs.coordinate_operation.UTMConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_إلى_WGS_84_ترانسفورماتيون` | `pyproj.crs.coordinate_operation.ToWGS84Transformation` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_ازيموثال_يكويديستانت_كونفيرسيون` | `pyproj.crs.coordinate_operation.AzimuthalEquidistantConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_البيرس_يكوال_اري_كونفيرسيون` | `pyproj.crs.coordinate_operation.AlbersEqualAreaConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_بول_روتاتيون_نيت_CDFCF_كونفيرسيون` | `pyproj.crs.coordinate_operation.PoleRotationNetCDFCFConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_بولار_ستيريوجرافيك_A_كونفيرسيون` | `pyproj.crs.coordinate_operation.PolarStereographicAConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_بولار_ستيريوجرافيك_B_كونفيرسيون` | `pyproj.crs.coordinate_operation.PolarStereographicBConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_ترانسفيرس_ميركاتور_كونفيرسيون` | `pyproj.crs.coordinate_operation.TransverseMercatorConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_جيوستاتيوناري_ساتيليت_كونفيرسيون` | `pyproj.crs.coordinate_operation.GeostationarySatelliteConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_روتاتيد_لاتيتود_لونجيتود_كونفيرسيون` | `pyproj.crs.coordinate_operation.RotatedLatitudeLongitudeConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_ستيريوجرافيك_كونفيرسيون` | `pyproj.crs.coordinate_operation.StereographicConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_سينوسويدال_كونفيرسيون` | `pyproj.crs.coordinate_operation.SinusoidalConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_فيرتيكال_بيرسبيكتيف_كونفيرسيون` | `pyproj.crs.coordinate_operation.VerticalPerspectiveConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_ازيموثال_يكوال_اري_كونفيرسيون` | `pyproj.crs.coordinate_operation.LambertAzimuthalEqualAreaConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_سيليندريكال_يكوال_اري_سكال_كونفيرسيون` | `pyproj.crs.coordinate_operation.LambertCylindricalEqualAreaScaleConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_سيليندريكال_يكوال_اري_كونفيرسيون` | `pyproj.crs.coordinate_operation.LambertCylindricalEqualAreaConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_كونفورمال_كونيك_1_SP_كونفيرسيون` | `pyproj.crs.coordinate_operation.LambertConformalConic1SPConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_لامبيرت_كونفورمال_كونيك_2_SP_كونفيرسيون` | `pyproj.crs.coordinate_operation.LambertConformalConic2SPConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_ميركاتور_A_كونفيرسيون` | `pyproj.crs.coordinate_operation.MercatorAConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_ميركاتور_B_كونفيرسيون` | `pyproj.crs.coordinate_operation.MercatorBConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_هوتين_وبليكوي_ميركاتور_B_كونفيرسيون` | `pyproj.crs.coordinate_operation.HotineObliqueMercatorBConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_ورثوجرافيك_كونفيرسيون` | `pyproj.crs.coordinate_operation.OrthographicConversion` | دالة |
| `باي_بروج_كرس_كوردينات_وبيراتيون_يكويديستانت_سيليندريكال_كونفيرسيون` | `pyproj.crs.coordinate_operation.EquidistantCylindricalConversion` | دالة |
| `باي_بروج_كرس_ينومس_داتوم_نوع` | `pyproj.crs.enums.DatumType` | دالة |
| `باي_بروج_كرس_ينومس_فيرتيكال_CS_اكسيس` | `pyproj.crs.enums.VerticalCSAxis` | دالة |
| `باي_بروج_كرس_ينومس_كارتيسيان_2_DCS_اكسيس` | `pyproj.crs.enums.Cartesian2DCSAxis` | دالة |
| `باي_بروج_كرس_ينومس_كوردينات_وبيراتيون_نوع` | `pyproj.crs.enums.CoordinateOperationType` | دالة |
| `باي_بروج_كرس_ينومس_يليبسويدال_2_DCS_اكسيس` | `pyproj.crs.enums.Ellipsoidal2DCSAxis` | دالة |
| `باي_بروج_كرس_ينومس_يليبسويدال_3_DCS_اكسيس` | `pyproj.crs.enums.Ellipsoidal3DCSAxis` | دالة |
| `باي_بروج_نيتورك_ضبط_كا_بوندل_مسار` | `pyproj.network.set_ca_bundle_path` | دالة |
| `باي_بروج_وتيلس_بيانات_نوع` | `pyproj.utils.DataType` | دالة |
| `باي_بروج_وتيلس_سترتوبول` | `pyproj.utils.strtobool` | دالة |
| `باي_بروج_وتيلس_نومبي_ينكودير` | `pyproj.utils.NumpyEncoder` | دالة |
| `باي_بروج_وتيلس_نومبي_ينكودير_افتراضي` | `pyproj.utils.NumpyEncoder.default` | دالة |
| `باي_بروج_وتيلس_هل_نول` | `pyproj.utils.is_null` | دالة |
| `باي_بروج_يكسيبتيونس_CRS_خطأ` | `pyproj.exceptions.CRSError` | دالة |
| `باي_بروج_يكسيبتيونس_بروج_خطأ` | `pyproj.exceptions.ProjError` | دالة |
| `باي_بروج_يكسيبتيونس_بيانات_دير_خطأ` | `pyproj.exceptions.DataDirError` | دالة |
| `باي_بروج_يكسيبتيونس_جيود_خطأ` | `pyproj.exceptions.GeodError` | دالة |
| `باي_بروج_ينومس_CRS_يكستينت_وس` | `pyproj.enums.CRSExtentUse` | دالة |
| `باي_بروج_ينومس_PJ_نوع` | `pyproj.enums.PJType` | دالة |
| `باي_بروج_ينومس_أساس_ينوم` | `pyproj.enums.BaseEnum` | دالة |
| `باي_بروج_ينومس_أساس_ينوم_إنشاء` | `pyproj.enums.BaseEnum.create` | دالة |
| `باي_بروج_ينومس_بروج_فيرسيون` | `pyproj.enums.ProjVersion` | دالة |
| `باي_بروج_ينومس_ترانسفورم_ديريكتيون` | `pyproj.enums.TransformDirection` | دالة |
| `باي_بروج_ينومس_جريد_افيلابيليتي_وس` | `pyproj.enums.GridAvailabilityUse` | دالة |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم` | `pyproj.enums.GeodIntermediateFlag` | دالة |
| `باي_بروج_ينومس_وكت_فيرسيون` | `pyproj.enums.WktVersion` | دالة |
| `باي_بروج_ينومس_ينتيرميديات_CRS_وس` | `pyproj.enums.IntermediateCRSUse` | دالة |
| `باي_بروج_PROJ_فيرسيون_STR` | `pyproj.PROJ_VERSION_STR` | ثابت |
| `باي_بروج_PROJ_كومبيليد_فيرسيون_STR` | `pyproj.PROJ_COMPILED_VERSION_STR` | ثابت |
| `باي_بروج_كرس_كوردينات_سيستيم_UNIT_METRE` | `pyproj.crs.coordinate_system.UNIT_METRE` | ثابت |
| `باي_بروج_كرس_كوردينات_سيستيم_UNIT_ديجري` | `pyproj.crs.coordinate_system.UNIT_DEGREE` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_AZIS_KEEP` | `pyproj.enums.GeodIntermediateFlag.AZIS_KEEP` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_AZIS_تجاهل` | `pyproj.enums.GeodIntermediateFlag.AZIS_DISCARD` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_DEL_S_NO_ريكالك` | `pyproj.enums.GeodIntermediateFlag.DEL_S_NO_RECALC` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_DEL_S_ريكالك` | `pyproj.enums.GeodIntermediateFlag.DEL_S_RECALC` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_NPTS_CEIL` | `pyproj.enums.GeodIntermediateFlag.NPTS_CEIL` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_NPTS_ROUND` | `pyproj.enums.GeodIntermediateFlag.NPTS_ROUND` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_NPTS_TRUNC` | `pyproj.enums.GeodIntermediateFlag.NPTS_TRUNC` | ثابت |
| `باي_بروج_ينومس_جيود_ينتيرميديات_علم_افتراضي` | `pyproj.enums.GeodIntermediateFlag.DEFAULT` | ثابت |

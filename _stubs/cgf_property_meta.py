# Stubs Generator
# import cgf_property_meta
# <module 'cgf_property_meta' (built-in)>


class pybind11_object(object):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(*args, **kwargs): pass
	__module__ = u'pybind11_builtins'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'pybind11_object'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass


class IMeta(pybind11_object):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(*args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'IMeta'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass


class AssetFilter(IMeta):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'AssetFilter'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass
	filters = property(lambda self: None)


class ColorSelect(IMeta):
	A8B8G8R8 = RangeType.A8B8G8R8
	A8R8G8B8 = RangeType.A8R8G8B8
	
	class Mode(pybind11_object):
		NO_LUMINANCE_ALPHA = Mode.NO_LUMINANCE_ALPHA
		USE_ALPHA = Mode.USE_ALPHA
		USE_LUMINANCE = Mode.USE_LUMINANCE
		def __delattr__(*args, **kwargs): pass
		__doc__ = u'Members:\n\n  USE_ALPHA\n\n  NO_LUMINANCE_ALPHA\n\n  USE_LUMINANCE'
		__entries = {u'USE_ALPHA': (Mode.USE_ALPHA, None), u'NO_LUMINANCE_ALPHA': (Mode.NO_LUMINANCE_ALPHA, None), u'USE_LUMINANCE': (Mode.USE_LUMINANCE, None)}
		def __eq__(self, *args, **kwargs): pass
		def __format__(*args, **kwargs): pass
		def __getattribute__(*args, **kwargs): pass
		def __getstate__(self, *args, **kwargs): pass
		def __hash__(self, *args, **kwargs): pass
		def __init__(self, *args, **kwargs): pass
		def __int__(self, *args, **kwargs): pass
		def __long__(self, *args, **kwargs): pass
		__members__ = {u'NO_LUMINANCE_ALPHA': Mode.NO_LUMINANCE_ALPHA, u'USE_LUMINANCE': Mode.USE_LUMINANCE, u'USE_ALPHA': Mode.USE_ALPHA}
		__module__ = 'cgf_property_meta'
		def __ne__(self, *args, **kwargs): pass
		def __new__(*args, **kwargs): pass
		__qualname__ = u'ColorSelect.Mode'
		def __reduce__(*args, **kwargs): pass
		def __reduce_ex__(*args, **kwargs): pass
		def __repr__(self, *args, **kwargs): pass
		def __setattr__(*args, **kwargs): pass
		def __setstate__(self, *args, **kwargs): pass
		def __sizeof__(*args, **kwargs): pass
		def __str__(*args, **kwargs): pass
		def __subclasshook__(*args, **kwargs): pass
		name = property(lambda self: None)
	
	NO_LUMINANCE_ALPHA = Mode.NO_LUMINANCE_ALPHA
	RGB_0to1 = RangeType.RGB_0to1
	RGB_0to255 = RangeType.RGB_0to255
	
	class RangeType(pybind11_object):
		A8B8G8R8 = RangeType.A8B8G8R8
		A8R8G8B8 = RangeType.A8R8G8B8
		RGB_0to1 = RangeType.RGB_0to1
		RGB_0to255 = RangeType.RGB_0to255
		def __delattr__(*args, **kwargs): pass
		__doc__ = u'Members:\n\n  A8B8G8R8\n\n  RGB_0to1\n\n  A8R8G8B8\n\n  RGB_0to255'
		__entries = {u'A8B8G8R8': (RangeType.A8B8G8R8, None), u'RGB_0to1': (RangeType.RGB_0to1, None), u'A8R8G8B8': (RangeType.A8R8G8B8, None), u'RGB_0to255': (RangeType.RGB_0to255, None)}
		def __eq__(self, *args, **kwargs): pass
		def __format__(*args, **kwargs): pass
		def __getattribute__(*args, **kwargs): pass
		def __getstate__(self, *args, **kwargs): pass
		def __hash__(self, *args, **kwargs): pass
		def __init__(self, *args, **kwargs): pass
		def __int__(self, *args, **kwargs): pass
		def __long__(self, *args, **kwargs): pass
		__members__ = {u'A8R8G8B8': RangeType.A8R8G8B8, u'RGB_0to1': RangeType.RGB_0to1, u'A8B8G8R8': RangeType.A8B8G8R8, u'RGB_0to255': RangeType.RGB_0to255}
		__module__ = 'cgf_property_meta'
		def __ne__(self, *args, **kwargs): pass
		def __new__(*args, **kwargs): pass
		__qualname__ = u'ColorSelect.RangeType'
		def __reduce__(*args, **kwargs): pass
		def __reduce_ex__(*args, **kwargs): pass
		def __repr__(self, *args, **kwargs): pass
		def __setattr__(*args, **kwargs): pass
		def __setstate__(self, *args, **kwargs): pass
		def __sizeof__(*args, **kwargs): pass
		def __str__(*args, **kwargs): pass
		def __subclasshook__(*args, **kwargs): pass
		name = property(lambda self: None)
	
	USE_ALPHA = Mode.USE_ALPHA
	USE_LUMINANCE = Mode.USE_LUMINANCE
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'ColorSelect'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass
	mode = property(lambda self: None)
	rangeType = property(lambda self: None)


class ComboBox(IMeta):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'ComboBox'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass
	autoComplete = property(lambda self: None)
	clearTextIndex = property(lambda self: None)
	filterable = property(lambda self: None)
	itemPreview = property(lambda self: None)


class Dependent(IMeta):
	ChangeKindMask = NotifyFlag.ChangeKindMask
	DependencyNotification = NotifyFlag.DependencyNotification
	MetaDataChange = NotifyFlag.MetaDataChange
	MultiSelectionNotification = NotifyFlag.MultiSelectionNotification
	
	class NotifyFlag(pybind11_object):
		ChangeKindMask = NotifyFlag.ChangeKindMask
		DependencyNotification = NotifyFlag.DependencyNotification
		MetaDataChange = NotifyFlag.MetaDataChange
		MultiSelectionNotification = NotifyFlag.MultiSelectionNotification
		ParentNotification = NotifyFlag.ParentNotification
		ValueChange = NotifyFlag.ValueChange
		def __and__(self, *args, **kwargs): pass
		def __delattr__(*args, **kwargs): pass
		__doc__ = u'Members:\n\n  ValueChange\n\n  MetaDataChange\n\n  ParentNotification\n\n  MultiSelectionNotification\n\n  ChangeKindMask\n\n  DependencyNotification'
		__entries = {u'ValueChange': (NotifyFlag.ValueChange, None), u'MetaDataChange': (NotifyFlag.MetaDataChange, None), u'ParentNotification': (NotifyFlag.ParentNotification, None), u'MultiSelectionNotification': (NotifyFlag.MultiSelectionNotification, None), u'ChangeKindMask': (NotifyFlag.ChangeKindMask, None), u'DependencyNotification': (NotifyFlag.DependencyNotification, None)}
		def __eq__(self, *args, **kwargs): pass
		def __format__(*args, **kwargs): pass
		def __ge__(self, *args, **kwargs): pass
		def __getattribute__(*args, **kwargs): pass
		def __getstate__(self, *args, **kwargs): pass
		def __gt__(self, *args, **kwargs): pass
		def __hash__(self, *args, **kwargs): pass
		def __init__(self, *args, **kwargs): pass
		def __int__(self, *args, **kwargs): pass
		def __invert__(self, *args, **kwargs): pass
		def __le__(self, *args, **kwargs): pass
		def __long__(self, *args, **kwargs): pass
		def __lt__(self, *args, **kwargs): pass
		__members__ = {u'ValueChange': NotifyFlag.ValueChange, u'MetaDataChange': NotifyFlag.MetaDataChange, u'MultiSelectionNotification': NotifyFlag.MultiSelectionNotification, u'DependencyNotification': NotifyFlag.DependencyNotification, u'ChangeKindMask': NotifyFlag.ChangeKindMask, u'ParentNotification': NotifyFlag.ParentNotification}
		__module__ = 'cgf_property_meta'
		def __ne__(self, *args, **kwargs): pass
		def __new__(*args, **kwargs): pass
		def __or__(self, *args, **kwargs): pass
		__qualname__ = u'Dependent.NotifyFlag'
		def __rand__(self, *args, **kwargs): pass
		def __reduce__(*args, **kwargs): pass
		def __reduce_ex__(*args, **kwargs): pass
		def __repr__(self, *args, **kwargs): pass
		def __ror__(self, *args, **kwargs): pass
		def __rxor__(self, *args, **kwargs): pass
		def __setattr__(*args, **kwargs): pass
		def __setstate__(self, *args, **kwargs): pass
		def __sizeof__(*args, **kwargs): pass
		def __str__(*args, **kwargs): pass
		def __subclasshook__(*args, **kwargs): pass
		def __xor__(self, *args, **kwargs): pass
		name = property(lambda self: None)
	
	ParentNotification = NotifyFlag.ParentNotification
	ValueChange = NotifyFlag.ValueChange
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'Dependent'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass
	flags = property(lambda self: None)
	properties = property(lambda self: None)


class ItemMeta(pybind11_object):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'ItemMeta'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass
	meta = property(lambda self: None)


class MinMax(IMeta):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'MinMax'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass


class PropertyTreeNode(pybind11_object):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(*args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'PropertyTreeNode'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass
	def findChild(self, *args, **kwargs): pass
	def parent(self, *args, **kwargs): pass
	def sibling(self, *args, **kwargs): pass
	def value(self, *args, **kwargs): pass


class ValueMap(IMeta):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'ValueMap'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass


class Visible(IMeta):
	def __delattr__(*args, **kwargs): pass
	__doc__ = None
	def __format__(*args, **kwargs): pass
	def __getattribute__(*args, **kwargs): pass
	def __hash__(*args, **kwargs): pass
	def __init__(self, *args, **kwargs): pass
	__module__ = 'cgf_property_meta'
	def __new__(*args, **kwargs): pass
	__qualname__ = 'Visible'
	def __reduce__(*args, **kwargs): pass
	def __reduce_ex__(*args, **kwargs): pass
	def __repr__(*args, **kwargs): pass
	def __setattr__(*args, **kwargs): pass
	def __sizeof__(*args, **kwargs): pass
	def __str__(*args, **kwargs): pass
	def __subclasshook__(*args, **kwargs): pass

__doc__ = u'Python bindings of cgf::registration::property metas'
__name__ = 'cgf_property_meta'
__package__ = None
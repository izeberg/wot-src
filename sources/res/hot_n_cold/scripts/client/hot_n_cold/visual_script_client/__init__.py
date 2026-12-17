from __future__ import absolute_import
from visual_script.misc import ASPECT
from visual_script.registrar import VSBlockRegistrar
from hot_n_cold.visual_script_client import death_blocks, level_blocks, size_blocks
g_blockRegistrar = VSBlockRegistrar(ASPECT.CLIENT, ASPECT.HANGAR)
g_blockRegistrar.regBlocksFromModule(death_blocks)
g_blockRegistrar.regBlocksFromModule(level_blocks)
g_blockRegistrar.regBlocksFromModule(size_blocks)
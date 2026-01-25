from conan import ConanFile
from conan.tools.files import copy, load
import os
import yaml

class SwcAPackage(ConanFile):
    def set_name(self):
        data = yaml.safe_load(load(self, os.path.join(self.recipe_folder, "conandata.yml")))
        self.name = data["metadata"]["component"].lower()

    def set_version(self):
        data = yaml.safe_load(load(self, os.path.join(self.recipe_folder, "conandata.yml")))
        self.version = data["version"]

    def export_sources(self):
        # We use '*' to catch everything or specify subfolders
        copy(self, "src/*.c", src=self.recipe_folder, dst=self.export_sources_folder)
        copy(self, "include/*.h", src=self.recipe_folder, dst=self.export_sources_folder)
        copy(self, "arxml/*.arxml", src=self.recipe_folder, dst=self.export_sources_folder)

    def package(self):
        # Conan automatically sets self.package_folder for you.
        # This takes files from 'export_sources' and puts them in the final package.
        copy(self, "*.c", src=self.source_folder, dst=os.path.join(self.package_folder, "src"))
        copy(self, "*.h", src=self.source_folder, dst=os.path.join(self.package_folder, "include"))
        copy(self, "*.arxml", src=self.source_folder, dst=os.path.join(self.package_folder, "arxml"))

    def package_info(self):
        # This tells consumers (the integration repo) where the headers are
        self.cpp_info.includedirs = ["include"]
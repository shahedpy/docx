class ContractContractorSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContractContractor
        fields = (
            'id',
            'contract',
            'contractor',
            'share',
            'contractor_type',
        )

    def validate_share(self, value):
        total_share = 0
        contract_id = self.initial_data.get('contract', None)
        if contract_id:
            contract = Contract.objects.filter(id=contract_id).first()
            if contract:
                total_share = contract.contract_contractors.aggregate(Sum('share'))['share__sum'] or 0 # noqa
        if total_share + value > 100:
            raise serializers.ValidationError("শেয়ার এর মোট পরিমাণ ১০০ এর বেশি হতে পারবে না") # noqa
        return value

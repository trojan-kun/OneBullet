#pragma once
#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "GameFramework/Character.h"
#include "Components/PrimitiveComponent.h"
#include "DptAudioWorld.generated.h"

class FNumericProperty;
class USoundWave;
class USoundAttenuation;
class UTimelineComponent;
struct FDptListener
{
    TWeakObjectPtr<AActor> Actor;
    FNumericProperty* Health = nullptr;
    double LastHealth = 0;
    TArray<TWeakObjectPtr<UTimelineComponent>> Timelines;
    bool bPlayer = false;
    bool bBindSword = false;
    FVector PreviousPosition = FVector::ZeroVector;
    float StepDistance = 0;
    int32 StepIndex = 0;
    bool bMoving = false;
    bool bButton = false;
};
UCLASS()
class OBDPTSOUND_API UDptAudioWorld : public UTickableWorldSubsystem
{
    GENERATED_BODY()
public:
    virtual void OnWorldBeginPlay(UWorld& World) override;
    virtual void Deinitialize() override;
    virtual void Tick(float DeltaSeconds) override;
    virtual TStatId GetStatId() const override;
private:
    TWeakObjectPtr<AActor> SwordTarget;
    uint64 SwordFrame = 0;
    UFUNCTION() void SwordContact(UPrimitiveComponent* Weapon, AActor* Other, UPrimitiveComponent* OtherComponent, int32 BodyIndex, bool bSweep, const FHitResult& Hit);
    UFUNCTION() void MovementChanged(ACharacter* Character, EMovementMode OldMode, uint8 OldCustom);
    void PlayerSteps(FDptListener& Listener, ACharacter* Character, float DeltaSeconds);
    void Spawned(AActor* Actor);
    void Track(AActor* Actor);
    void Play(FName Id, AActor* Actor, float Gain);
    UFUNCTION() void Destroyed(AActor* Actor);
    TArray<FDptListener> Listeners;
    FDelegateHandle SpawnHandle;
    UPROPERTY() TMap<FName,TObjectPtr<USoundWave>> Sounds;
    UPROPERTY() TObjectPtr<USoundAttenuation> Attenuation;
};

#include "DptAudioWorld.h"
#include "Modules/ModuleManager.h"
#include "Components/TimelineComponent.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "HAL/IConsoleManager.h"
#include "GameFramework/Actor.h"
#include "Kismet/GameplayStatics.h"
#include "Sound/SoundAttenuation.h"
#include "Sound/SoundWave.h"
#include "UObject/Package.h"
#include "UObject/UnrealType.h"
IMPLEMENT_MODULE(FDefaultModuleImpl, OBDptSound)

static TAutoConsoleVariable<float> DptStride(TEXT("ob.Audio.StepCm"),155.f,TEXT("Ground distance per footfall"));
static TAutoConsoleVariable<float> DptImpactGain(TEXT("ob.Audio.ImpactGain"),1.18f,TEXT("Enemy reaction gain"));
static bool DescendsFrom(AActor* A, const TCHAR* Path)
{
    for (UClass* C=A->GetClass(); C; C=C->GetSuperClass())
        if (C->GetPathName()==Path) return true;
    return false;
}
static double ReadHealth(AActor* A, FNumericProperty* P)
{
    void* V=P->ContainerPtrToValuePtr<void>(A);
    return P->IsFloatingPoint() ? P->GetFloatingPointPropertyValue(V) : P->GetSignedIntPropertyValue(V);
}
void UDptAudioWorld::OnWorldBeginPlay(UWorld& W)
{
    Super::OnWorldBeginPlay(W);
    FString Map=W.GetOutermost()->GetName();
    if (!W.StreamingLevelsPrefix.IsEmpty())
        Map.ReplaceInline(*W.StreamingLevelsPrefix,TEXT(""));
    if (Map!=TEXT("/Game/System/Level/Level_One/LVL_Dpt")) return;
    for (const TCHAR* Id : {TEXT("Shot"),TEXT("HitA"),TEXT("HitB"),TEXT("Death"),TEXT("Door"),TEXT("Button"),TEXT("Explosion"),TEXT("Hurt"),TEXT("Sword"),TEXT("Step1"),TEXT("Step2"),TEXT("Step3"),TEXT("Jump"),TEXT("Land")})
    {
        FString Path=FString::Printf(TEXT("/Game/OB_Dpt_AudioV3/%s.%s"),Id,Id);
        if (USoundWave* Sound=LoadObject<USoundWave>(nullptr,*Path)) Sounds.Add(FName(Id),Sound);
        else UE_LOG(LogTemp,Error,TEXT("OBDptSound: missing %s"),*Path);
    }
    Attenuation=NewObject<USoundAttenuation>(this);
    Attenuation->Attenuation.FalloffDistance=3800.f;
    SpawnHandle=W.AddOnActorSpawnedHandler(FOnActorSpawned::FDelegate::CreateUObject(this,&UDptAudioWorld::Spawned));
    for(TActorIterator<AActor> It(&W);It;++It) Track(*It);
}
void UDptAudioWorld::Spawned(AActor* A)
{
    if (DescendsFrom(A,TEXT("/Game/Bullets/ExplosiveBullet/BP_Explosion.BP_Explosion_C")))
        Play(TEXT("Explosion"),A,1.05f);
    else if (DescendsFrom(A,TEXT("/Game/Bullets/BP_BasicBullet.BP_BasicBullet_C")))
        Play(TEXT("Shot"),A,.78f);
    else Track(A);
}
void UDptAudioWorld::Track(AActor* A)
{
    FDptListener L;
    L.Actor=A;
    L.bPlayer=DescendsFrom(A,TEXT("/Game/Characters/Player/BP_OneBulletCharacter.BP_OneBulletCharacter_C"));
    L.bBindSword=DescendsFrom(A,TEXT("/Game/Characters/Enemies/Melee/BP_EnemyMelee.BP_EnemyMelee_C"));
    if (L.bPlayer || DescendsFrom(A,TEXT("/Game/Characters/Enemies/BP_BaseEnemy.BP_BaseEnemy_C")))
    {
        L.Health=FindFProperty<FNumericProperty>(A->GetClass(),L.bPlayer ? TEXT("LifeCounts") : TEXT("Health"));
        if (!L.Health) return;
        L.LastHealth=ReadHealth(A,L.Health);
        if (L.bPlayer)
        {
            L.PreviousPosition=A->GetActorLocation();
            if (auto* Character=Cast<ACharacter>(A))
                Character->MovementModeChangedDelegate.AddUniqueDynamic(this,&UDptAudioWorld::MovementChanged);
        }
        A->OnDestroyed.AddUniqueDynamic(this,&UDptAudioWorld::Destroyed);
    }
    else
    {
        L.bButton=DescendsFrom(A,TEXT("/Game/ActorsObject/PassagesSystem/DoorOpener/BP_BaseDoorOpenerButton.BP_BaseDoorOpenerButton_C"));
        if (!L.bButton && !DescendsFrom(A,TEXT("/Game/ActorsObject/PassagesSystem/Door/BP_BaseDoor.BP_BaseDoor_C"))) return;
        TInlineComponentArray<UTimelineComponent*> Timelines(A);
        for (auto* T : Timelines) L.Timelines.Add(T);
    }
    Listeners.Add(MoveTemp(L));
}
void UDptAudioWorld::Destroyed(AActor* A)
{
    for (FDptListener& L : Listeners)
        if (L.Actor.Get(true)==A && L.Health && L.LastHealth>0 && ReadHealth(A,L.Health)<=0)
        {
            Play(L.bPlayer ? TEXT("Hurt") : TEXT("Death"),A,1.f);
            L.LastHealth=0;
            break;
        }
}
void UDptAudioWorld::SwordContact(UPrimitiveComponent*, AActor* Other, UPrimitiveComponent*, int32, bool, const FHitResult&)
{
    if (Other && Other==UGameplayStatics::GetPlayerCharacter(this,0))
    {
        SwordTarget=Other;
        SwordFrame=GFrameCounter;
    }
}
void UDptAudioWorld::MovementChanged(ACharacter* C, EMovementMode Previous, uint8)
{
    if (!C->IsLocallyControlled()) return;
    const auto* Movement=C->GetCharacterMovement();
    if (Movement->IsFalling() && Previous!=MOVE_Falling && Movement->Velocity.Z>0.f)
        Play(TEXT("Jump"),C,.45f);
    if (Previous==MOVE_Falling && Movement->IsMovingOnGround())
        Play(TEXT("Land"),C,.64f);
}
void UDptAudioWorld::PlayerSteps(FDptListener& L,ACharacter* C,float Dt)
{
    const FVector Position=C->GetActorLocation();
    const float Distance=FVector::Dist2D(Position,L.PreviousPosition);
    L.PreviousPosition=Position;
    const auto* M=C->GetCharacterMovement();
    if (!C->IsLocallyControlled() || !M->IsMovingOnGround() || Distance<.1f || Distance>1.5f*M->GetMaxSpeed()*Dt+5.f)
    {
        L.StepDistance=0;
        return;
    }
    const float Stride=FMath::Max(30.f,DptStride.GetValueOnGameThread());
    L.StepDistance+=Distance;
    if (L.StepDistance>=Stride)
    {
        const FName Steps[]={TEXT("Step1"),TEXT("Step2"),TEXT("Step3")};
        Play(Steps[L.StepIndex],C,.39f);
        L.StepIndex=(L.StepIndex+1)%3;
        L.StepDistance=FMath::Fmod(L.StepDistance,Stride);
    }
}
void UDptAudioWorld::Tick(float Dt)
{
    for(int32 I=Listeners.Num()-1; I>=0; --I)
    {
        FDptListener& L=Listeners[I];
        AActor* A=L.Actor.Get();
        if (!A) { Listeners.RemoveAtSwap(I); continue; }
        if (L.bBindSword)
        {
            if (FObjectPropertyBase* P=FindFProperty<FObjectPropertyBase>(A->GetClass(),TEXT("Weapen")))
            {
                if (auto* Sword=Cast<UPrimitiveComponent>(P->GetObjectPropertyValue_InContainer(A)))
                {
                    Sword->OnComponentBeginOverlap.AddUniqueDynamic(this,&UDptAudioWorld::SwordContact);
                    L.bBindSword=false;
                }
            }
            else L.bBindSword=false;
        }
        if (L.Health)
        {
            if (L.bPlayer) if (auto* C=Cast<ACharacter>(A)) PlayerSteps(L,C,Dt);
            double HP=ReadHealth(A,L.Health);
            if (HP<L.LastHealth && L.LastHealth>0)
            {
                if (L.bPlayer)
                {
                    Play(TEXT("Hurt"),A,.85f);
                    if (SwordTarget.Get()==A && GFrameCounter-SwordFrame<=1)
                        Play(TEXT("Sword"),A,.67f);
                    SwordTarget.Reset();
                }
                else Play(HP<=0 ? TEXT("Death") : (FMath::RandBool()?TEXT("HitA"):TEXT("HitB")),A,DptImpactGain.GetValueOnGameThread());
            }
            L.LastHealth=HP;
        }
        else
        {
            bool Moving=false;
            for(const auto& T : L.Timelines) if (T.IsValid() && T->IsPlaying()) { Moving=true; break; }
            if (Moving && !L.bMoving) Play(L.bButton?TEXT("Button"):TEXT("Door"),A,L.bButton?.65f:.8f);
            L.bMoving=Moving;
        }
    }
}
void UDptAudioWorld::Play(FName Id,AActor* A,float Gain)
{
    if (auto* S=Sounds.Find(Id))
    {
        if(Id==FName(TEXT("Shot")) || A==UGameplayStatics::GetPlayerCharacter(this,0)) UGameplayStatics::PlaySound2D(this,S->Get(),Gain,FMath::FRandRange(.975f,1.025f));
        else UGameplayStatics::PlaySoundAtLocation(this,S->Get(),A->GetActorLocation(),FRotator::ZeroRotator,Gain,1.f,0.f,Attenuation);
    }
}
void UDptAudioWorld::Deinitialize()
{
    if (SpawnHandle.IsValid()) GetWorld()->RemoveOnActorSpawnedHandler(SpawnHandle);
    Listeners.Empty();
    Super::Deinitialize();
}
TStatId UDptAudioWorld::GetStatId() const { RETURN_QUICK_DECLARE_CYCLE_STAT(UDptAudioWorld,STATGROUP_Tickables); }
